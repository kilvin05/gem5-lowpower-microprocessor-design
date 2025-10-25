# iot_lowpower.py - gem5 configuration for a low-power IoT processor
from m5.objects import *

system = System()
system.clk_domain = SrcClockDomain()
system.clk_domain.clock = '1GHz'
system.clk_domain.voltage_domain = VoltageDomain(voltage='1.0V')
system.mem_mode = 'timing'
system.mem_ranges = [AddrRange('512MB')]

# CPU definition (5-stage pipeline equivalent)
system.cpu = TimingSimpleCPU()

# Cache hierarchy
system.l1i = L1_ICache(size='32kB')
system.l1d = L1_DCache(size='32kB')
system.l2 = L2Cache(size='256kB')

system.membus = SystemXBar()
system.cpu.icache_port = system.l1i.cpu_side
system.cpu.dcache_port = system.l1d.cpu_side
system.l1i.mem_side = system.membus.slave
system.l1d.mem_side = system.membus.slave
system.l2.cpu_side = system.membus.master
system.l2.mem_side = system.membus.slave
system.system_port = system.membus.slave

# Memory controller
system.mem_ctrl = DDR3_1600_8x8()
system.mem_ctrl.range = system.mem_ranges[0]
system.mem_ctrl.port = system.membus.master

root = Root(full_system=False, system=system)
m5.instantiate()

print("Starting simulation for low-power IoT processor...")
exit_event = m5.simulate()
print('Exiting @ tick %i because %s' % (m5.curTick(), exit_event.getCause()))
