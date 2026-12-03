# 2026-12-03T12:38:54.569360725
import vitis

client = vitis.create_client()
client.set_workspace(path="TP4_FPGA_software")

platform = client.get_component(name="platform_01")
status = platform.build()

comp = client.get_component(name="TP4_service")
comp.build()

vitis.dispose()

