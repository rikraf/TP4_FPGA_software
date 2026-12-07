# 2026-12-07T12:50:56.225985153
import vitis

client = vitis.create_client()
client.set_workspace(path="TP4_FPGA_software")

platform = client.get_component(name="platform_01")
status = platform.build()

comp = client.get_component(name="TP4_service")
comp.build()

status = platform.update_hw(hw_design = "$COMPONENT_LOCATION/../../TP4_1CHIP_RAW_VCU128/TP4_1CHIP_RAW_V20252.hw_export/design_1_wrapper_13.xsa")

status = platform.build()

status = platform.build()

comp.build()

