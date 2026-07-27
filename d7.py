print('****** Début du N°7 ******')
print()

a = []
a.append(['Société', 'Adresse', 'Dirigeant', 'Poste', 'Lien'])

nom = 'ISERE HABITAT'
adresse = '10 B AV DES FTPF, 38130 ECHIROLLES'
dirigeant = 'Nicole HERNANDEZ'
poste = 'Présidente du conseil d\'administration'
lien = 'https://www.societe.com/societe/isere-habitat-998318711.html'

r = [nom, adresse, dirigeant, poste, lien]
a.append(r)

import pandas as pd
pd.DataFrame(a).to_csv('dirigeantISERE.csv', index=False, header=False)


print()
# Compléter ici



print()
print('****** Fin du N°7 ******')