# 2026-12-16T14:36:10.388643509
import vitis

client = vitis.create_client()
client.set_workspace(path="TP4_FPGA_software")

platform = client.get_component(name="platform_01")
status = platform.update_hw(hw_design = "$COMPONENT_LOCATION/../../TP4_1CHIP_CRUNCHED_VCU128/TP4_1CHIP_CRUNCHED.hw_export/design_1_wrapper_07.xsa")

status = platform.build()

comp = client.get_component(name="TP4_service")
status = comp.clean()

status = platform.build()

comp.build()

