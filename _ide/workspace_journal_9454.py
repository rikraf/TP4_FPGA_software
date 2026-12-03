# 2026-05-13T10:31:52.446127298
import vitis

client = vitis.create_client()
client.set_workspace(path="TP4_1CHIP_RAW_V20252.software")

platform = client.get_component(name="platform_01")
domain = platform.get_domain(name="standalone_microblaze_riscv_0")

status = domain.set_config(option = "lib", param = "lwip220_mem_size", value = "131072", lib_name="lwip220")

status = domain.set_config(option = "lib", param = "lwip220_pbuf_pool_size", value = "256", lib_name="lwip220")

status = platform.build()

status = platform.build()

comp = client.get_component(name="TP4_service")
comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

vitis.dispose()

