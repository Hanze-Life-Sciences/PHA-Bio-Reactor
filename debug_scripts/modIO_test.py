import revpimodio2

def main(ct: revpimodio2.Cycletools) -> None:

    if ct.first:
        # Enter script logic
        ct.core.a1green(ct.flag10c)

        ct.var.counter = 0

    #ct.core.wd_toggle()

    test_Activate_IO(ct)

    #print("Reactor -> ERROR: ", Exception)

    if ct.last:
        # Exit script logic
        ct.core.a1green(False)

def test_Activate_IO(ct: revpimodio2.Cycletools):

    if ct.var.counter == 50:
        ct.io.v1_2(not ct.io.v1_2)

        ct.var.counter = 0

    else:
        ct.var.counter = ct.var.counter + 1

revpimodio2.run_plc(main, cycletime=50) # 50 Ms is the default