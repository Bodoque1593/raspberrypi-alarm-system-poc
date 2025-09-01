from gpiozero import LED, Button
from time import sleep

class SevenSeg:
    def __init__(self):
      

        self.a = LED(9, active_high=False)   
        self.b = LED(10, active_high=False)  
        self.c = LED(8, active_high=False)   
        self.d = LED(13, active_high=False)  
        self.e = LED(17, active_high=False)  
        self.f = LED(11, active_high=False) 
        self.g = LED(12, active_high=False)  


    def all_off(self):
        self.a.off(); 
        self.b.off(); 
        self.c.off(); 
        self.d.off();
        self.e.off(); 
        self.f.off(); 
        self.g.off();

    def Clear(self):

        self.all_off()

    def Show0(self):
        self.all_off()
        self.a.on();
        self.b.on();
        self.c.on(); 
        self.d.on(); 
        self.e.on(); 
        self.f.on();

    def Show1(self):
        self.all_off()
        self.b.on();
        self.c.on();

    def Show2(self):
        self.all_off()
        self.a.on();
        self.b.on(); 
        self.d.on(); 
        self.e.on(); 
        self.g.on();

    def Show3(self):
        self.all_off()
        self.a.on(); 
        self.b.on(); 
        self.c.on(); 
        self.d.on(); 
        self.g.on()

    def ShowL(self):
        self.all_off()
        self.d.on(); 
        self.e.on(); 
        self.f.on();

    def ShowH(self):
        self.all_off();
        self.b.on(); 
        self.c.on(); 
        self.e.on(); 
        self.f.on(); 
        self.g.on();

    def FlashF(self):
        
        for _ in range(3):
            self.ShowL()
            sleep(0.3)

            
            self.Clear()
            sleep(0.3)

    def FlashH(self):
        for _ in range(3):


            self.ShowH()

            sleep(0.3)



            self.Clear()
            sleep(0.3)

    def CountP(self):  #desde 0
        self.Show0();
        sleep(0.5)
        self.Show1();
        sleep(0.5)
        self.Show2(); 
        sleep(0.5)
        self.Show3(); 
        sleep(0.5)

    def CountDown(self):  #desde 3
        self.Show3();
        sleep(0.5)
        self.Show2(); 
        sleep(0.5)
        self.Show1(); 
        sleep(0.5)
        self.Show0(); 
        sleep(0.5)


#----------------------------------------------------------------------------------------------------------------------------------


if __name__ == "__main__":  
    
    
    
    
    disp = SevenSeg()

    
    btn_flash = Button(19, pull_up=True)  #  L y H 
    btn_up    = Button(5, pull_up=True)   # Conteo hacia arriba
    btn_down  = Button(6, pull_up=True)   # Conteo hacia abajo
    btn_clear = Button(21, pull_up=True)  # Limpiar display

    try:
        while True:
            if btn_flash.is_pressed:
                disp.FlashF()
                sleep(0.3)
                disp.FlashH()

            if btn_up.is_pressed:
                disp.CountP()

            if btn_down.is_pressed:
                disp.CountDown()

            if btn_clear.is_pressed:
                disp.Clear()

            sleep(0.1)

    except KeyboardInterrupt:
        disp.Clear()
        
