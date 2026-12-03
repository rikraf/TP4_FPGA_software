# 2026-05-04T15:05:12.621418541
import vitis

client = vitis.create_client()
client.set_workspace(path="TP4_1CHIP_RAW_V20252.software")

platform = client.get_component(name="platform_01")
domain = platform.get_domain(name="standalone_microblaze_riscv_0")

status = domain.regenerate()

status = platform.build()

status = platform.build()

comp = client.get_component(name="TP4_service")
comp.build()

component = client.get_component(name="TP4_service")

lscript = component.get_ld_script(path="/home/richardraffanti/xilproj/TP4_1CHIP_RAW_V20252/TP4_1CHIP_RAW_V20252.software/TP4_service/src/lscript.ld")

lscript.regenerate()

lscript.set_stack_size("0x2000")

lscript.set_heap_size("0x2000")

status = platform.build()

comp.build()

status = platform.update_hw(hw_design = "$COMPONENT_LOCATION/../../TP4_1CHIP_RAW_V20252.hw_export/design_1_wrapper_05.xsa")

lscript.regenerate()

status = comp.clean()

status = platform.build()

lscript.regenerate()

lscript.set_stack_size("0x2000")

lscript.set_heap_size("0x2000")

status = platform.build()

comp.build()

status = platform.update_hw(hw_design = "$COMPONENT_LOCATION/../../TP4_1CHIP_RAW_V20252.hw_export/design_1_wrapper_06.xsa")

status = domain.regenerate()

status = platform.build()

lscript.regenerate()

lscript.set_stack_size("0x2000")

lscript.set_heap_size("0x2000")

status = comp.clean()

status = platform.build()

comp.build()

status = domain.regenerate()

status = platform.build()

status = comp.clean()

status = platform.build()

comp.build()

status = domain.regenerate()

status = platform.build()

status = comp.clean()

status = platform.build()

comp.build()

status = platform.build()

status = comp.clean()

status = platform.build()

comp.build()

status = platform.build()

status = platform.build()

status = platform.build()

status = platform.build()

status = comp.clean()

status = platform.build()

comp.build()

status = domain.regenerate()

status = platform.build()

status = comp.clean()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = comp.clean()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

vitis.dispose()

