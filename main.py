import ttkbootstrap as tb
from ttkbootstrap.constants import *

class BMICalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("BMI Kalkulyator")
        self.root.geometry("350x450")
        self.root.resizable(False, False) # Oynani qotirish
        
        # --- SARLAVHA ---
        title_lbl = tb.Label(
            self.root, 
            text="Tana Massasi Indeksi", 
            font=('Helvetica', 18, 'bold'),
            bootstyle="primary"
        )
        title_lbl.pack(pady=25)
        
        # --- KIRITISH MAYDONLARI ---
        input_frame = tb.Frame(self.root)
        input_frame.pack(pady=10, padx=25, fill=X)
        
        # Vazn (kg)
        tb.Label(input_frame, text="Vazningiz (kg):", font=('Helvetica', 11)).pack(anchor=W, pady=(0, 5))
        self.weight_entry = tb.Entry(input_frame, font=('Helvetica', 12))
        self.weight_entry.pack(fill=X, pady=(0, 15))
        
        # Bo'y (sm)
        tb.Label(input_frame, text="Bo'yingiz (sm):", font=('Helvetica', 11)).pack(anchor=W, pady=(0, 5))
        self.height_entry = tb.Entry(input_frame, font=('Helvetica', 12))
        self.height_entry.pack(fill=X, pady=(0, 20))
        
        # --- HISOBLASH TUGMASI ---
        calc_btn = tb.Button(
            self.root, 
            text="Hisoblash", 
            bootstyle="primary", 
            command=self.calculate
        )
        calc_btn.pack(fill=X, padx=25, pady=5)
        
        # --- NATIJA QISMI ---
        self.result_lbl = tb.Label(self.root, text="0.0", font=('Helvetica', 32, 'bold'))
        self.result_lbl.pack(pady=(20, 5))
        
        self.desc_lbl = tb.Label(self.root, text="Natijani bilish uchun ma'lumot kiriting", font=('Helvetica', 12))
        self.desc_lbl.pack()

    def calculate(self):
        try:
            # Qiymatlarni olish
            weight = float(self.weight_entry.get())
            height_cm = float(self.height_entry.get())
            
            # Noldan kichik yoki unga teng sonlar kiritilishining oldini olish
            if weight <= 0 or height_cm <= 0:
                self.show_error("Qiymatlar noldan katta bo'lishi kerak!")
                return
                
            # sm ni metrga o'tkazish
            height_m = height_cm / 100  
            
            # BMI formulasini hisoblash: Vazn / (Bo'y kvadratga)
            bmi = weight / (height_m ** 2)
            
            # Natijani ekranga chiqarish (1 xona aniqlikda)
            self.result_lbl.config(text=f"{bmi:.1f}")
            
            # Holatni aniqlash va ranglarni moslash
            if bmi < 18.5:
                desc = "Vazn yetishmovchiligi"
                style = "info"
            elif 18.5 <= bmi < 25:
                desc = "Vazningiz me'yorda"
                style = "success"
            elif 25 <= bmi < 30:
                desc = "Ortiqcha vazn"
                style = "warning"
            else:
                desc = "Semizlik holati"
                style = "danger"
                
            self.result_lbl.config(bootstyle=style)
            self.desc_lbl.config(text=desc, bootstyle=style)
            
        except ValueError:
            # Agar harf yoki noto'g'ri belgi kiritilsa
            self.show_error("Iltimos, faqat raqam kiriting!")
            
    def show_error(self, message):
        self.result_lbl.config(text="Xato", bootstyle="danger")
        self.desc_lbl.config(text=message, bootstyle="danger")

if __name__ == "__main__":
    # 'darkly' mavzusi qorong'i va professional ko'rinish beradi
    app = tb.Window(themename="darkly")
    BMICalculator(app)
    app.mainloop()