# 2026-04-28T20:23:15.496674654
import vitis

client = vitis.create_client()
client.set_workspace(path="TP4_1CHIP_RAW_V20252.software")

platform = client.get_component(name="platform_01")
status = platform.build()

comp = client.get_component(name="TP4_service")
status = comp.clean()

status = platform.build()

comp.build()

status = platform.build()

comp = client.get_component(name="peripheral_tests")
comp.build()

domain = platform.get_domain(name="standalone_microblaze_riscv_0")

status = domain.regenerate()

status = platform.build()

comp = client.get_component(name="TP4_service")
status = comp.clean()

status = platform.build()

comp.build()

component = client.get_component(name="peripheral_tests")

lscript = component.get_ld_script(path="/home/richardraffanti/xilproj/TP4_1CHIP_RAW_V20252/TP4_1CHIP_RAW_V20252.software/peripheral_tests/src/lscript.ld")

lscript.set_stack_size("0x200")

lscript.set_heap_size("0x2000")

status = platform.build()

comp = client.get_component(name="peripheral_tests")
comp.build()

lscript.set_stack_size("0x2000")

status = platform.build()

comp.build()

comp = client.create_app_component(name="memory_tests",platform = "$COMPONENT_LOCATION/../platform_01/export/platform_01/platform_01.xpfm",domain = "standalone_microblaze_riscv_0",template = "memory_tests")

comp = client.get_component(name="memory_tests")
status = comp.clean()

status = platform.build()

comp.build()

status = platform.build()

comp = client.get_component(name="TP4_service")
comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

vitis.dispose()

