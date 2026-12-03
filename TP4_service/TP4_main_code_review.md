# TP4_main.c code review notes

Review of `src/TP4_main.c` and `src/TP4_main.h`, 2026-11-27. Notes only: no code was changed
during the review, apart from the 0x32/0x33 column-number fix noted at the end.
Nothing here has been tested on hardware; the "worth checking" items are what the code
appears to do.

Line numbers refer to `TP4_main.c` as it was at review time.

## Likely bugs

1. **A read command can process other commands in the middle of itself** (line 923).
   - `read_response()` calls `xemacif_input()` while it waits, and that can call
     `recv_callback()` again before the first command has finished.
   - If the host sends another 0x16 or 0x17 before the read reply arrives, the second
     command goes out on the slow-control link while the first is still waiting. It can
     empty the FIFO or put a write response where the read expects its data, and it
     overwrites the shared `send_buf` / `cmd_pbuf`.
   - This matters most if the host ever sends commands back to back.
   - Fix: a "busy" flag that makes the nested call drop or queue packets, or remove the
     `xemacif_input()` call and accept the longer block.

2. **The 0x17 reply can overrun `send_buf`.**
   - The reply is 8·(N+2)+2 bytes, with N taken straight from the packet (up to 255),
     but `send_buf` is only 1440 bytes. Any N above 177 writes past the end of the buffer.
   - Fix: clamp N.

3. **No command checks its packet length.**
   - 0x32/0x33 read 1024 bytes of data, 0x40 reads 10 bytes, and 0x11 reads 8 bytes,
     whatever the packet's actual length (`p->len`) is.
   - A short packet makes them read past the end of the packet buffer.
   - 0x16 and 0x17 also read up to 3 bytes too far when the length isn't 4-aligned.

4. **The ASIC writes done at startup leave responses in the FIFO** (lines 348–349).
   - `WriteASICReg32(0xa030/0xa031)` never reads back the ASIC's responses.
   - 0x16 doesn't empty the FIFO before sending, so `check_wresponse()` for the host's
     first write reads the stale 0xA030 response, decides it's for the wrong register,
     and sends no ACK.
   - This only applies if the host doesn't send a 0x05 reset first, because 0x05 empties
     the FIFO.

5. **The serial-number check breaks when the number wraps around** (line 573).
   - `ser_no` is 16 bits but `last_cmd_pkt_ser_no` is an `int`, so going from 0xFFFF to
     0 prints "skipped -65536 packets".
   - A host resend after a missing ACK always prints "repeated" and runs the write again.
     That's harmless for most registers, but not for action registers such as 0xA033,
     the ADC trigger.

6. **The CMAC startup can hang forever** (line 307).
   - It waits for `CMAC_RX_ALIGNED` with no timeout and no message.
   - With no 100G cable or link, the board never gets as far as listening for 1GbE
     commands, and nothing on the console says why.

7. **Several readback paths can't report a failure.**
   - `ReadASICReg32()` ignores `check_resp_FIFO()` failing and returns `vals[2]` without
     it ever being set, so a failed ADC read puts garbage in the HK packet.
   - 0x27 and 0x28 send their reply even after an I2C error, with stale bytes in it.

8. **`pbuf_alloc()` results are never checked** in `udp_cmd_reply`, `udp_hk_packet_send`,
   `read_response` or 0x18. `send_ok()` checks the result but then copies into it anyway.

9. **The ACK packet sends stale data.** `send_ok()` sends 24 bytes but only sets the first
   4; the other 20 are whatever was left in `send_buf`.

## Worth checking on hardware

- **The FIFO-count waits don't agree with each other.** The comment at line 893 says the
  word count lags by 2.
  - `read_response()` takes the lag into account: it waits for count ≥ N when N+2 words
    are expected.
  - `check_resp_FIFO(2/3)` and `read_bulk_resp` (count ≥ 320) wait for the full number
    of words.
  - If the comment is right, those three would always time out. They might only seem to
    work because the timeout itself acts as a delay. Either the comment or those waits
    is wrong.
- **The `check_resp_FIFO` timeout may be shorter than an ADC conversion.**
  - It counts loop iterations (0x40000) rather than measuring time. Depending on how long
    each AXI read takes, that could be under the 28 ms the ADC needs.
  - Busy-wait loops (`for (delay…)`) appear about 15 times, and how long each lasts
    depends on CPU clock and compiler optimization. `usleep()` would be more predictable.
- **The HK tick is 1.25 s, not 250 ms.** The timer interrupts every 250 ms, but
  `TcpFastTmrFlag` is set only on every 5th interrupt. The comments at line 373 and
  line 40 say 250 ms and "1/4 sec". The cold-boot comment (line 183) also says 15 s,
  while the printout and the loop both give 30 s.

## Reused and shadowed names

- **`delay`** is a global `volatile int` (line 73), and is declared again as a local in
  `main` (241), `recv_callback` (445), `SendHK` (1063), `WriteASICReg32` (1308) and
  `ReadASICReg32` (1329). Only the commented-out `check_wresponse` uses the global, so
  it can go.
- **`send_buf`** is a global, and `read_bulk_resp(u8* send_buf)` (line 1629) shadows it
  with its parameter. That works only because 0x18 happens to pass the global in.
- **`recv_callback` locals** (`i`, `word`, `cmd`, `words`, `wait_time`) are shared by
  every case.
  - In 0x17, `i` is first a byte index and then reused for `read_response`'s error code.
  - `wait_time` is declaredpbuf with an initializer in case 0x16 (line 584) and only assigned
    in 0x17 (line 634). That works because a jump to `case 0x17` skips over the
    initializer, but moving either case breaks it.
- **Variables declared without braces in 0x18.** 0x18 declares `num_packets`,
  `num_reads`, `top` and `p32` with no braces around the case. The comment at line 656
  asks why it needs `delay = 0;` first. The reason is that before C23, a case label must
  be followed by a statement, not a declaration. Putting `{ }` around the case body
  fixes that and stops those names leaking into the cases after it. 0x26–0x28 already
  use braces.
- **`Status`** is a global `u32` used both for driver return codes and for
  `read_bulk_resp`'s `int` result.

## Smaller correctness and readability issues

- **Broken `#ifdef` line in 0x17** (line 621):
  `#ifdef PRINT_PKT_MSG	if (ser_no == …)`. The compiler ignores the `if` on that line,
  so with `PRINT_PKT_MSG` turned on, the "repeated" error prints on every read.
- **No `break` after 0x41.** It's harmless while 0x41 is the last case, but the next case
  added after it will fall through. There's also no `default:` to report unknown command
  IDs.
- **0x18 loop count doesn't match its comment.** The comment says 112 packets but the loop
  sends 113. It also prints to the console once per packet and on every FIFO poll, which
  slows it down a lot.
- **If `read_bulk_resp` times out, the FIFO isn't emptied**, so every later packet in that
  0x18 run is out of step.
- **0x07 cleanup:** the comment on the "off" branch says "Deassert Pause" but the code
  asserts it; `(science_enable = 0);` has stray parentheses; and `science_enable` is
  never read.
- **0x20 comment typo** (line 699): the `hk_mode` comment runs straight into the comment
  for the next block.
- **Wrong comment about where commands are handled** (line 428). It says `recv_callback`
  is "called by the TEMAC interrupt", but in lwIP RAW mode it's called from
  `xemacif_input()` in the main loop. That matters for the first bug above.
- **The wait time uses floating point.** `wait_time = 0.8*(p->len) + 1` does float
  maths, which is done in software on this CPU and is slow. Integer `(4*len)/5 + 1` gives
  the same result.
- **Silent no-op in `Write_GPIO`.** Without `CRUNCHED`, calls for ports 2 and 3 update the
  stored copy of the register but never write the hardware, with no warning. The comment
  "Set up for two regs but only using one" is out of date.
- **Unparenthesized address macros in the header.** For example, `SEND_CMD_ADDR` is
  `BASE+0xC`; they're fine where they're used now, but easy to misuse later.
- **`csum<<16` in `Write_Headers`.** This shifts a value that has been promoted to `int`
  into the sign bit, which is technically undefined. Use `(u32)csum << 16`.
- **Interrupt callback signature mismatch.** The timer interrupt is registered with
  `TmrPtr` as its callback argument, but `timer_callback()` takes no parameters.
- **Magic interrupt numbers.** `XIntc_Enable(IntPtr, 0/1)` uses bare numbers instead of
  the `XPAR_FABRIC_…_INTR` constants.
- **Misleading define name.** `ENABLE_RESEND` actually turns on the write ACK.

## Dead code and unused items

- **Unused globals:** `Temp1`–`Temp4`, `test`, `payload_ptr`, `serno_from_host`,
  `loopcount`, `last_write_resp_serno`, `elapsed_time`, `max_xmit_interval_timer`,
  `last_rx_frames`, `first_fcs_read`, and `tickcntr`. `tickcntr` is also a `u64`
  updated from an interrupt on a 32-bit CPU.
- **`udp_received`** is set and cleared but does nothing.
- **Unused counters:** `Tcp_Slowtimer`, and `temp[8]` in `main`.
- **Leftover functions:**
  - Unused: `debug_eth_fifo`, and `print_eth_stats`, which has no prototype.
  - Commented out: a second `check_wresponse`, `ascii_to_val`, and the TEMAC debug block
    in 0x20.
  - The `CRUNCHED` test patterns in `Set_Gain/Offset_LUT` have LOW == HIGH, so their
    region logic does nothing.
- **Header file:**
  - It has no include guard.
  - It declares `static` functions, which belong in the `.c` file.
  - `INTC`/`INTC_HANDLER` refer to the Zynq interrupt controller (`XScuGic`), and
    `TIMER_CNTR_0` is unused.

## Structural suggestions

- **Split `recv_callback`** (about 450 lines) into one small function per command, for
  example `static void cmd_write_asic(const u8 *cmdp, u16 len)`. That fixes the
  shared-variable problems, gives each handler an obvious place for its length check,
  and makes the switch read like the command table in the manual.
- **Factor out the repeated "send words to the ASIC and wait" code.** It appears 4 times
  (0x16, 0x17, `WriteASICReg32`, `ReadASICReg32`). Doing the same for
  allocate/copy/send/free (repeated 6 times) lets the existing `udp_cmd_reply()` be used
  everywhere. `Write_Headers` repeats a three-line block 15 times and could use a small
  helper.
- **Tidy the formatting.** Tabs and spaces are mixed, and indentation inside the switch is
  inconsistent (0x26–0x28 sit at a different level), which makes the case structure hard
  to follow.

## Already fixed

- 0x32/0x33 read the column number from one byte only (`(u16)*(cmdp+2)`), so columns
  256–447 couldn't be reached. Changed to `cmdp[2] | (cmdp[3] << 8)` (lines 853 and 856).
  Not yet compiled or committed.
