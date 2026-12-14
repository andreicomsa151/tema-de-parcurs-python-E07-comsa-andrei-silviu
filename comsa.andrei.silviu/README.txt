================================================================================
TEMA DE PARCURS PYTHON - PROGRAMARE ORIENTATA PE OBIECTE SI VIZUALIZAREA DATELOR
================================================================================
Student:          Comsa Andrei-Silviu
Grupa / Echipa:   421 / E07 (coleg echipa: Stan Simon Emil)
Departament:      E07_Comsa_Stan
Parametri:        X = 13 ("Andrei-Silviu") | Y = 5 ("Comsa") | X % 6 = 1
Locatie Teams:    Shared > General > rezolvare.tema.de.parcurs > 421 > E07 > comsa.andrei.silviu
GitHub Repo:      https://github.com/andreicomsa151/tema-de-parcurs-python-E07-comsa-andrei-silviu
Branch Git:       comsa.andrei.silviu
Link AI Share:    https://share.gemini.google/3ti7XpaHCR1n

--------------------------------------------------------------------------------
1. STRUCTURA PROIECTULUI (8 FISIERE)
--------------------------------------------------------------------------------
comsa.andrei.silviu/
  |-- Documentatie_Tema_Python_Comsa_Andrei_Silviu_E07.docx
  |-- README.txt
  |-- requirements.txt
  |-- problema1/
  |     |-- problema1.py        (Clasele Employee si Manager)
  |     |-- test_problema1.py   (Bonus: 5 teste unitare cu pytest)
  |-- problema2/
        |-- data.csv            (Setul de date furnizat in tema)
        |-- problema2.py        (Cele 3 grafice cu pandas si matplotlib)
        |-- problema2_gui.py    (Bonus: Aplicatie desktop Tkinter cu grafice)

--------------------------------------------------------------------------------
2. PREREQUISITES & INSTALARE (WINDOWS CMD)
--------------------------------------------------------------------------------
1. Deschideti Command Prompt (cmd.exe) in folderul comsa.andrei.silviu
2. Creati si activati mediul virtual:
     python -m venv .venv
     .venv\Scripts\activate
3. Instalati bibliotecile externe:
     pip install -r requirements.txt

--------------------------------------------------------------------------------
3. COMENZI DE RULARE
--------------------------------------------------------------------------------
1. Problema 1 (OOP - Employee & Manager):
     cd problema1
     python problema1.py

2. Bonus Problema 1 (Teste automate Pytest):
     python -m pytest test_problema1.py -v

3. Problema 2 (Analiza CSV si 3 grafice Matplotlib):
     cd ..\problema2
     python problema2.py

4. Bonus Problema 2 (Interfata grafica nativa Tkinter):
     python problema2_gui.py
