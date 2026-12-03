# 2026-03-03T00:25:07.920572584
import vitis

client = vitis.create_client()
client.set_workspace(path="TP4_1CHIP_RAW_V20252.software")

platform = client.get_component(name="platform_01")
status = platform.build()

status = platform.build()

comp = client.get_component(name="TP4_service")
status = comp.clean()

status = platform.build()

comp.build()

domain = platform.get_domain(name="standalone_microblaze_riscv_0")

status = domain.regenerate()

status = platform.build()

status = comp.clean()

status = platform.build()

comp.build()

status = domain.set_config(option = "lib", param = "lwip220_memp_n_pbuf", value = "8", lib_name="lwip220")

status = domain.regenerate()

status = platform.build()

status = platform.build()

status = comp.clean()

status = platform.build()

comp.build()

comp = client.create_app_component(name="peripheral_tests",platform = "$COMPONENT_LOCATION/../platform_01/export/platform_01/platform_01.xpfm",domain = "standalone_microblaze_riscv_0",template = "peripheral_tests")

status = platform.build()

comp = client.get_component(name="peripheral_tests")
comp.build()

status = domain.regenerate()

status = platform.build()

status = comp.clean()

status = platform.build()

comp.build()

status = domain.set_config(option = "proc", param = "proc_extra_compiler_flags", value = "-O0 -g -ffunction-sections -fdata-sections -Wall -Wextra -fno-tree-loop-distribute-patterns")

status = domain.regenerate()

status = platform.build()

status = comp.clean()

status = platform.build()

comp.build()

status = platform.update_hw(hw_design = "$COMPONENT_LOCATION/../../TP4_1CHIP_RAW_V20252.hw_export/design_1_wrapper_03.xsa")

status = platform.build()

comp = client.get_component(name="TP4_service")
status = comp.clean()

status = platform.build()

comp.build()

status = domain.regenerate()

status = platform.build()

status = platform.build()

comp.build()

