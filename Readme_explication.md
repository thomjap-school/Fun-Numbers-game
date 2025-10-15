# 🎯 Jeu du Juste Prix (version console)

## 🧩 Description
Ce programme est une petite implémentation en Python du jeu **"Le Juste Prix"**.  
Le but est simple : deviner le **prix mystère**, un nombre aléatoire compris entre **1** et **99 999**, en un nombre limité d’essais.

À chaque tentative :
- Le programme indique **"+"** si le nombre proposé est **trop petit**.  
- Il indique **"-"** si le nombre proposé est **trop grand**.  
- Si le nombre est correct, le joueur gagne la partie 🎉.

---

## ⚙️ Fonctionnement du code

### 1. Importations
```python
import random
import time
