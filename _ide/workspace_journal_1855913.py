# 2026-03-02T23:00:35.717121155
import vitis

client = vitis.create_client()
client.set_workspace(path="TP4_1CHIP_RAW_V20252.software")

comp = client.get_component(name="TP4_service")
status = comp.clean()

platform = client.get_component(name="platform_01")
status = platform.build()

comp.build()

component = client.get_component(name="TP4_service")

lscript = component.get_ld_script(path="/home/richardraffanti/xilproj/TP4_1CHIP_RAW_V20252/TP4_1CHIP_RAW_V20252.software/TP4_service/src/lscript.ld")

lscript.regenerate()

status = comp.clean()

status = platform.build()

comp.build()

domain = platform.get_domain(name="standalone_microblaze_riscv_0")

status = domain.set_config(option = "lib", param = "lwip220_pbuf_pool_size", value = "16", lib_name="lwip220")

status = domain.regenerate()

status = platform.build()

status = comp.clean()

status = platform.build()

comp.build()

status = domain.set_config(option = "proc", param = "proc_extra_compiler_flags", value = "-O0 -g -ffunction-sections -fdata-sections -Wall -Wextra -fno-tree-loop-distribute-patterns")

status = platform.build()

status = comp.clean()

status = platform.build()

comp.build()

status = domain.set_config(option = "lib", param = "lwip220_mem_size", value = "16384", lib_name="lwip220")

status = domain.set_config(option = "lib", param = "lwip220_mem_size", value = "32768", lib_name="lwip220")

status = comp.clean()

status = comp.clean()

status = platform.build()

status = platform.build()

comp.build()

status = domain.set_config(option = "lib", param = "lwip220_mem_size", value = "16384", lib_name="lwip220")

status = platform.build()

status = platform.build()

comp.build()

status = domain.set_config(option = "lib", param = "lwip220_debug_options", value = "false", lib_name="lwip220")

status = platform.build()

comp.build()

status = platform.build()

status = platform.build()

comp.build()

status = domain.set_config(option = "lib", param = "lwip220_debug", value = "true", lib_name="lwip220")

status = domain.set_config(option = "lib", param = "lwip220_debug_options", value = "true", lib_name="lwip220")

status = platform.build()

status = platform.build()

comp.build()

status = domain.set_config(option = "lib", param = "lwip220_mem_size", value = "32768", lib_name="lwip220")

status = domain.regenerate()

status = platform.build()

status = platform.build()

comp.build()

status = platform.build()

status = comp.clean()

status = platform.build()

comp.build()

status = domain.set_config(option = "lib", param = "lwip220_pbuf_pool_size", value = "32", lib_name="lwip220")

status = domain.regenerate()

status = platform.build()

status = comp.clean()

status = platform.build()

comp.build()

status = comp.clean()

status = platform.build()

comp.build()

comp.set_app_config(key = "USER_LINK_NO_START_FILES", values = ["-nostartfiles"])

status = comp.clean()

status = platform.build()

comp.build()

comp.set_app_config(key = "USER_LINK_NO_START_FILES", values = [""])

comp.set_app_config(key = "USER_LINK_NO_STDLIB", values = ["-nostdlib"])

status = comp.clean()

status = platform.build()

comp.build()

comp.set_app_config(key = "USER_LINK_NO_STDLIB", values = [""])

lscript = component.get_ld_script(path="/home/richardraffanti/xilproj/TP4_1CHIP_RAW_V20252/TP4_1CHIP_RAW_V20252.software/TP4_service/TP4_raw/src/lscript.ld")

lscript.set_stack_size("0x1000")

status = comp.clean()

status = platform.build()

comp.build()

lscript.set_stack_size("0x2000")

status = comp.clean()

status = platform.build()

comp.build()

status = domain.set_config(option = "proc", param = "proc_extra_compiler_flags", value = "-O2 -g -ffunction-sections -fdata-sections -Wall -Wextra -fno-tree-loop-distribute-patterns")

status = platform.build()

status = platform.build()

comp.build()

status = domain.regenerate()

status = platform.build()

status = platform.build()

comp.build()

status = domain.set_config(option = "proc", param = "proc_extra_compiler_flags", value = "-O0 -g -ffunction-sections -fdata-sections -Wall -Wextra -fno-tree-loop-distribute-patterns")

status = domain.regenerate()

status = platform.build()

status = platform.build()

comp.build()

status = domain.set_config(option = "proc", param = "proc_extra_compiler_flags", value = "-O2-g -ffunction-sections -fdata-sections -Wall -Wextra -fno-tree-loop-distribute-patterns")

status = domain.regenerate()

status = platform.build()

status = platform.build()

status = domain.set_config(option = "proc", param = "proc_extra_compiler_flags", value = "-O2 -g -ffunction-sections -fdata-sections -Wall -Wextra -fno-tree-loop-distribute-patterns")

status = domain.regenerate()

status = platform.build()

status = platform.build()

comp.build()

vitis.dispose()

