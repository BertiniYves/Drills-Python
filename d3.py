print('****** Début du N°3 ******')
print()
import time

debut = time.time()
while True:
    time.sleep(0.2)
    print("en cours...")
    if time.time() - debut > 200:
        break

print()
print('****** Fin du N°3 ******')