# 2026-12-03T12:40:10.542647030
import vitis

client = vitis.create_client()
client.set_workspace(path="TP4_FPGA_software")

client.delete_component(name="memory_tests")

client.delete_component(name="peripheral_tests")

