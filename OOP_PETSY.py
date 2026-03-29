import tkinter as tk
from tkinter import messagebox
from tkinter import PhotoImage

class InitialWindow(tk.Tk):
    def __init__(self, start_app_callback):
        super().__init__()
        self.start_app_callback = start_app_callback

        self.title("Dobrodošli")
        self.geometry("800x600")
        self.configure(bg="pink")

        # Nadodala sam početnu sliku adopt
        self.intro_image = PhotoImage(file='C:\\Users\\PC\\Desktop\\adopt.png')  
        self.intro_label = tk.Label(self, image=self.intro_image, bg="pink")
        self.intro_label.pack(expand=True)

        #Klik na sliku
        self.intro_label.bind("<Button-1>", self.on_image_click)

    def on_image_click(self, event):
        self.destroy()  # Zatvara se početni prozor sa slikom
        self.start_app_callback()  # Poziva se glavna aplikacija za udomljavanje
        
class AnimalAdoptionApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Udomljavanje nezbrinutih Životinja")
        self.configure(bg="pink")
        self.geometry("800x600")

        self.create_widgets()
        self.load_animal_data()

    def create_widgets(self):
        self.title_label = tk.Label(self, text="Udomljavanje nezbrinutih Životinja", bg="pink", fg="white", font=("Helvetica", 24, "bold"))
        self.title_label.pack(pady=20)

        self.animal_listbox = tk.Listbox(self, bg="white", fg="black", font=("Helvetica", 14))
        self.animal_listbox.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        self.animal_listbox.bind("<<ListboxSelect>>", self.on_animal_select)

        self.animal_image_label = tk.Label(self, bg="pink")
        self.animal_image_label.pack(pady=10)

        self.animal_description = tk.Text(self, height=10, wrap=tk.WORD, bg="white", fg="black", font=("Helvetica", 14))
        self.animal_description.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

        self.adopt_button = tk.Button(self, text="Udomi", command=self.adopt_animal, bg="white", fg="black", font=("Helvetica", 14))
        self.adopt_button.pack(pady=20)

    def load_animal_data(self):
        self.animals = [
            {"name": "Marin", "description": "Marin je vesela i razigrana mačka. Voli se maziti i traži dom pun ljubavi.", "image": "path/to/marin.png"},
            {"name": "Karlo", "description": "Karlo je pametan i odan pas. Traži aktivnu obitelj koja će ga voljeti i brinuti o njemu.", "image": "path/to/karlo.png"},
            {"name": "Korina", "description": "Korina je umiljata kunićica koja voli mir i tišinu. Idealna za obitelj s djecom.", "image": "path/to/korina.png"},
            {"name": "Eugen", "description": "Eugen je energičan mačak koja voli istraživati. Traži obitelj koja će joj pružiti puno pažnje.", "image": "path/to/eugen.png"},
            {"name": "SnoopDog", "description": "SnoopDog je lojalan i umiljat pas. Savršen za obitelj s djecom.", "image": "path/to/snoopdog.png"},
            {"name": "Nikola", "description": "Nikola je mirna i nježna mačka koja voli društvo. Idealan prijatelj za starije osobe.", "image": "path/to/nikola.png"},
            {"name": "Tomo", "description": "Tomo je mlad i aktivan pas. Voli trčati i igrati se s loptom.", "image": "path/to/nikola.png"},
            {"name": "Dominik", "description": "Dominik je predivaa mačak koji se voli sunčati vani. Traži dom pun ljubavi.", "image": "path/to/dominik.png"},
            {"name": "Edgar", "description": "Edgar je mlado štene koje voli istraživati i igrati se. Traži obitelj koja će ga zabavljati.", "image": "path/to/edgar.png"},
            {"name": "Dea", "description": "Dea je umiljata mačka koja voli sunčanje i drijemanje. Idealna za mirnu obitelj.", "image": "path/to/dea.png"},
            {"name": "Mateo", "description": "Mateo je odan pas koji voli šetnje. Savršen za aktivnu obitelj.", "image": "path/to/mateo.png"},
            {"name": "Gabriela", "description": "Gabriela je vesela mačka koja voli igrati se s igračkama. Traži dom pun ljubavi.", "image": "path/to/gabriela.png"},
            {"name": "Vedran", "description": "Vedran je pametan pas koji voli učiti nove trikove. Idealan za obitelj s djecom.", "image": "path/to/vedran.png"},
            {"name": "Veronika", "description": "Veronika je nježna i mirna maca. Voli se maziti i traži miran dom.", "image": "path/to/veronika.png"}
        ]

        for animal in self.animals:
            self.animal_listbox.insert(tk.END, animal["name"])

    def on_animal_select(self, event):
        selected_index = self.animal_listbox.curselection()
        if selected_index:
            selected_animal = self.animals[selected_index[0]]
            self.show_animal_details(selected_animal)

    def show_animal_details(self, animal):
        self.animal_description.delete(1.0, tk.END)
        self.animal_description.insert(tk.END, animal["description"])

        try:
            image = PhotoImage(file=animal["image"])
            self.animal_image_label.configure(image=image)
            self.animal_image_label.image = image
        except Exception as e:
            self.animal_image_label.configure(text="Nema slike", image="")
            self.animal_image_label.image = None

    def adopt_animal(self):
        selected_index = self.animal_listbox.curselection()
        if selected_index:
            selected_animal = self.animals[selected_index[0]]
            response = messagebox.askyesno("Udomljavanje", f"Jeste li sigurni da želite udomiti {selected_animal['name']}?")
            if response:
                messagebox.showinfo("Udomljavanje", f"Čestitamo! Udomili ste {selected_animal['name']}.")
                self.animal_listbox.delete(selected_index)
                del self.animals[selected_index[0]]
                self.animal_description.delete(1.0, tk.END)
                self.animal_image_label.configure(image="")
                self.animal_image_label.image = None
        else:
            messagebox.showwarning("Udomljavanje", "Molimo odaberite životinju koju želite udomiti.")

def start_main_app():
    app = AnimalAdoptionApp()
    app.mainloop()

if __name__ == "__main__":
    intro_window = InitialWindow(start_main_app)
    intro_window.mainloop()
