# 2026-05-04T10:40:53.698965270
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

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = platform.update_hw(hw_design = "$COMPONENT_LOCATION/../../TP4_1CHIP_RAW_V20252.hw_export/design_1_wrapper_06.xsa")

status = domain.regenerate()

status = platform.build()

status = platform.build()

comp.build()

status = platform.build()

status = platform.build()

comp.build()

component = client.get_component(name="TP4_service")

lscript = component.get_ld_script(path="/home/richardraffanti/xilproj/TP4_1CHIP_RAW_V20252/TP4_1CHIP_RAW_V20252.software/TP4_service/src/lscript.ld")

lscript.update_memory_region("lmb_bram_if_cntlr_0_memory_0", "0x0", "0x100000")

status = comp.clean()

status = platform.build()

comp.build()

status = domain.regenerate()

status = platform.build()

status = comp.clean()

status = platform.build()

comp.build()

status = domain.regenerate()

status = comp.clean()

status = domain.regenerate()

vitis.dispose()

