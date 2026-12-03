# 2026-03-02T22:36:12.757734626
import vitis

client = vitis.create_client()
client.set_workspace(path="TP4_1CHIP_RAW_V20252.software")

platform = client.get_component(name="platform_01")
domain = platform.get_domain(name="standalone_microblaze_riscv_0")

status = domain.regenerate()

status = domain.set_config(option = "proc", param = "proc_extra_compiler_flags", value = " -O0 -g -ffunction-sections -fdata-sections -Wall -Wextra -fno-tree-loop-distribute-patterns")

status = platform.build()

status = platform.build()

comp = client.get_component(name="TP4_service")
comp.build()

status = platform.build()

comp.build()

status = comp.clean()

status = platform.build()

comp.build()

status = domain.set_config(option = "proc", param = "proc_extra_compiler_flags", value = " -O2 -g -ffunction-sections -fdata-sections -Wall -Wextra -fno-tree-loop-distribute-patterns")

status = platform.build()

status = comp.clean()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = comp.clean()

status = platform.build()

comp.build()

vitis.dispose()

