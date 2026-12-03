# 2026-10-15T13:40:31.896541530
import vitis

client = vitis.create_client()
client.set_workspace(path="TP4_1CHIP_RAW_V20252.software")

platform = client.get_component(name="platform_01")
status = platform.update_hw(hw_design = "$COMPONENT_LOCATION/../../../TP4_1CHIP_multipair/TP4_1CHIP_multipair.hw_export/design_1_wrapper_04.xsa")

status = platform.build()

comp = client.get_component(name="TP4_service")
status = comp.clean()

status = platform.build()

comp.build()

status = platform.update_hw(hw_design = "$COMPONENT_LOCATION/../../../TP4_1CHIP_multipair/TP4_1CHIP_multipair.hw_export/design_1_wrapper_04.xsa")

status = platform.build()

status = comp.clean()

status = platform.build()

comp.build()

vitis.dispose()

