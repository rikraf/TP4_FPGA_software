# 2026-03-02T22:11:00.480944608
import vitis

client = vitis.create_client()
client.set_workspace(path="TP4_1CHIP_RAW_V20252.software")

platform = client.create_platform_component(name = "platform_01",hw_design = "$COMPONENT_LOCATION/../../TP4_1CHIP_RAW_V20252.hw_export/design_1_wrapper_01.xsa",os = "standalone",cpu = "microblaze_riscv_0",domain_name = "standalone_microblaze_riscv_0",compiler = "gcc")

platform = client.get_component(name="platform_01")
domain = platform.get_domain(name="standalone_microblaze_riscv_0")

status = domain.set_lib(lib_name="lwip220", path="/opt/2025.2/Vitis/data/embeddedsw/ThirdParty/sw_services/lwip220_v1_3")

status = domain.set_config(option = "lib", param = "lwip220_mem_size", value = "32768", lib_name="lwip220")

status = domain.set_config(option = "lib", param = "lwip220_pbuf_pool_size", value = "32", lib_name="lwip220")

status = domain.set_config(option = "lib", param = "lwip220_stats_options", value = "false", lib_name="lwip220")

status = domain.set_config(option = "lib", param = "lwip220_tcp", value = "false", lib_name="lwip220")

comp = client.create_app_component(name="TP4_service",platform = "$COMPONENT_LOCATION/../platform_01/export/platform_01/platform_01.xpfm",domain = "standalone_microblaze_riscv_0")

comp = client.get_component(name="TP4_service")
status = comp.import_files(from_loc="", files=["/home/richardraffanti/xilproj/TP4_1CHIP_RAW_2026/TP4_100Gb.software/TP4_raw"], is_skip_copy_sources = False)

status = platform.build()

comp.build()

status = platform.build()

status = comp.clean()

status = platform.build()

comp.build()

vitis.dispose()

