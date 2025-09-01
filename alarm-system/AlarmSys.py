from tkinter import Tk, Label, Button as TkButton
from gpiozero import LED, Button as GPIOButton
from time import sleep

class AlarmSys:

    def __init__(self, root):
        self.root = root
        self.armed = False

    
        self.a = LED(9, active_high=False)
        self.b = LED(25, active_high=False)
        self.c = LED(8, active_high=False)
        self.d = LED(17, active_high=False)
        self.e = LED(12, active_high=False)
        self.f = LED(11, active_high=False)
        self.g = LED(10, active_high=False)

        self.led_red = LED(21)


        self.z1 = GPIOButton(22, pull_up=True)
        self.z2 = GPIOButton(5, pull_up=True)
        self.z3 = GPIOButton(6, pull_up=True)
        self.z4 = GPIOButton(19, pull_up=True)
        self.on_off = GPIOButton(26, pull_up=True)
        self.reset_btn = GPIOButton(24, pull_up=True)


        self.lblZ1 = Label(root, text="Z1", width=10, bg="gray")
        self.lblZ2 = Label(root, text="Z2", width=10, bg="gray")
        self.lblZ3 = Label(root, text="Z3", width=10, bg="gray")
        self.lblZ4 = Label(root, text="Z4", width=10, bg="gray")
        self.lblStatus = Label(root, text="Off", width=20, bg="gray")

        self.lblZ1.grid(row=0, column=0, padx=10, pady=5)
        self.lblZ2.grid(row=1, column=0, padx=10, pady=5)
        self.lblZ3.grid(row=2, column=0, padx=10, pady=5)
        self.lblZ4.grid(row=3, column=0, padx=10, pady=5)
        self.lblStatus.grid(row=4, column=0, columnspan=2, pady=10)

  
        TkButton(root, text="Activate", width=10, command=self.Activate).grid(row=0, column=1, padx=10)
        TkButton(root, text="Deactivate", width=10, command=self.Deactivate).grid(row=1, column=1, padx=10)
        TkButton(root, text="Reset", width=10, command=self.Reset).grid(row=2, column=1, padx=10)

        self.z1.when_pressed = lambda: self.CheckZone(self.lblZ1, "Z1", 1)
        self.z2.when_pressed = lambda: self.CheckZone(self.lblZ2, "Z2", 2)
        self.z3.when_pressed = lambda: self.CheckZone(self.lblZ3, "Z3", 3)
        self.z4.when_pressed = lambda: self.CheckZone(self.lblZ4, "Z4", 4)

        self.on_off.when_pressed = self.on_offff
        self.reset_btn.when_pressed = self.Reset

    def AllOff(self):
        self.a.off(); 
        self.b.off(); 
        self.c.off();
        self.d.off(); 
        self.e.off(); 
        self.f.off(); 
        self.g.off();

    def Activate(self):
        if not self.armed:
            self.armed = True
            self.led_red.on()
            self.ShowLetter("A")
            self.lblStatus.config(text="On", bg="green")

    def Deactivate(self):
        if self.armed:
            self.armed = False
            self.led_red.off()
            self.ShowDigit(0)
            self.lblStatus.config(text="Off", bg="red")

    def ShowLetter(self, l):
        self.AllOff()
        if l == "A":
            self.a.on(); 
            self.b.on();
            self.c.on(); 
            self.f.on();
            self.g.on();
        elif l == "R":
            self.a.on(); 
            self.b.on(); 
            self.e.on(); 
            self.g.on();
        elif l == "H":
            self.b.on(); 
            self.c.on(); 
            self.e.on(); 
            self.f.on(); 
            self.g.on();

    def ShowDigit(self, n):
        self.AllOff()
        if n == 0:
            self.a.on(); 
            self.b.on(); 
            self.c.on(); 
            self.d.on(); 
            self.e.on(); 
            self.f.on();
        elif n == 1:
            self.b.on();
            self.c.on();
        elif n == 2:
            self.a.on(); 
            self.b.on(); 
            self.d.on(); 
            self.e.on(); 
            self.g.on()
        elif n == 3:
            self.a.on(); 
            self.b.on(); 
            self.c.on(); 
            self.d.on(); 
            self.g.on();

    def FlashLetter(self, l, t=3):
        for _ in range(t):
            self.ShowLetter(l)
            sleep(0.3)
            self.AllOff()
            sleep(0.3)

    def CheckZone(self, label, name, num):
        if self.armed:
            self.FlashLetter("H")
            self.led_red.blink(on_time=0.3, off_time=0.3, n=3, background=True)
            self.ShowDigit(num)
            label.config(text=name + ": A", bg="orange")

    def Reset(self):
        self.armed = False
        self.led_red.off()
        for _ in range(2):
            self.led_red.on(); sleep(0.3)
            self.led_red.off(); sleep(0.3)
        self.ShowLetter("R")
        self.lblStatus.config(text="R", bg="yellow")
        self.lblZ1.config(text="Z1", bg="white")
        self.lblZ2.config(text="Z2", bg="white")
        self.lblZ3.config(text="Z3", bg="white")
        self.lblZ4.config(text="Z4", bg="white")

    def on_offff(self):
        if self.armed:
            self.Deactivate()
        else:
            self.Activate()

root = Tk()
app = AlarmSys(root)
root.mainloop()
