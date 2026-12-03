# 2026-05-01T13:26:33.351392201
import vitis

client = vitis.create_client()
client.set_workspace(path="TP4_1CHIP_RAW_V20252.software")

platform = client.get_component(name="platform_01")
status = platform.update_hw(hw_design = "$COMPONENT_LOCATION/../../TP4_1CHIP_RAW_V20252.hw_export/design_1_wrapper_05.xsa")

status = platform.build()

comp = client.get_component(name="TP4_service")
comp.build()

status = platform.build()

status = platform.build()

comp = client.get_component(name="memory_tests")
comp.build()

status = platform.build()

comp = client.get_component(name="TP4_service")
comp.build()

domain = platform.get_domain(name="standalone_microblaze_riscv_0")

status = domain.regenerate()

status = platform.build()

status = comp.clean()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

vitis.dispose()

