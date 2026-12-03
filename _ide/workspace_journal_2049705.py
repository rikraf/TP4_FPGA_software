# 2026-03-02T23:33:32.525502915
import vitis

client = vitis.create_client()
client.set_workspace(path="TP4_1CHIP_RAW_V20252.software")

platform = client.get_component(name="platform_01")
status = platform.update_hw(hw_design = "$COMPONENT_LOCATION/../../TP4_1CHIP_RAW_V20252.hw_export/design_1_wrapper_02.xsa")

status = platform.build()

status = platform.build()

comp = client.get_component(name="TP4_service")
comp.build()

status = comp.clean()

status = platform.build()

comp.build()

vitis.dispose()

