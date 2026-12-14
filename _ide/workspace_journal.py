# 2026-12-14T10:41:49.790896994
import vitis

client = vitis.create_client()
client.set_workspace(path="TP4_FPGA_software")

platform = client.get_component(name="platform_01")
status = platform.update_hw(hw_design = "$COMPONENT_LOCATION/../../TP4_1CHIP_multipair/TP4_1CHIP_multipair.hw_export/design_1_wrapper_singleETU_1.xsa")

status = platform.build()

comp = client.get_component(name="TP4_service")
status = comp.clean()

status = platform.build()

comp.build()

status = platform.build()

status = comp.clean()

status = platform.build()

comp.build()

