import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, FallingEdge


@cocotb.test()
async def vga_horizontal_sync_and_io(dut):
    """Check reset, unused IO and a complete VGA horizontal sync period."""
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    cocotb.start_soon(Clock(dut.clk, 40, unit="ns").start())
    await ClockCycles(dut.clk, 5)
    await FallingEdge(dut.clk)
    dut.rst_n.value = 1
    # Let gate-level paths settle after reset before sampling the outputs.
    await ClockCycles(dut.clk, 100)

    sync = []
    for _ in range(800):
        await FallingEdge(dut.clk)
        assert dut.uo_out.value.is_resolvable, f"Unknown VGA output: {dut.uo_out.value}"
        value = int(dut.uo_out.value)
        sync.append((value >> 7) & 1)
        assert (value >> 3) & 1 == 1, "VSync should be high on the first line"
        assert int(dut.uio_oe.value) == 0, "Bidirectional pins should be inputs"
        assert int(dut.uio_out.value) == 0, "Unused outputs should be low"

    assert sync.count(0) == 96, "HSync should be low for 96 of 800 clocks"
    transitions = sum(sync[i] != sync[(i + 1) % len(sync)] for i in range(len(sync)))
    assert transitions == 2, "HSync should contain one pulse per line"
