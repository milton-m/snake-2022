"""
17 rutor (x-led), 15 rutor (y-led), 4 rutor med huvud inkluderat (start-storlek)
"""

import pygame
from time import sleep
from copy import deepcopy

RUTORX = 17
RUTORY = 15

RUTSTORLEK = 30
SKÄRMX = RUTORX*RUTSTORLEK
SKÄRMY = RUTORY*RUTSTORLEK

LJUS_BEIGE = (255, 237, 196)
MÖRK_BEIGE = (250, 232, 191)
LJUS_BLÅ = (80, 80, 255)
MÖRK_BLÅ = (0, 0, 255)


# Skapa brädet
rad = ["" for i in range(RUTORX)]
tomt_bräde = [list(rad) for i in range(RUTORY)]
"""
for i in range(len(bräde)):
    print(bräde[i])
    print()
"""

bräde = []

huvud_info  = [4, 7, 0] # (kolumn, rad, riktning (0 - höger, 1 - upp, 2 - vänster, 3 - ned))

print(bräde)
pygame.init()
skärm = pygame.display.set_mode((SKÄRMX,SKÄRMY))

def rita_bräde():
    ljus_ruta = True
    for rad in range(RUTORY):
        for kolumn in range(RUTORX):
            if bräde[rad][kolumn] == "":
                if ljus_ruta:
                    rut_färg = LJUS_BEIGE
                else:
                    rut_färg = MÖRK_BEIGE
            else:
                rut_färg = MÖRK_BLÅ
            pygame.draw.rect(skärm, rut_färg, (kolumn*RUTSTORLEK, rad*RUTSTORLEK, RUTSTORLEK, RUTSTORLEK))
            ljus_ruta = not ljus_ruta   # Alternerar sanningsvärdet

kör = True
while kör:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_d and huvud_info[2] != 2:
                huvud_info[2] = 0
            elif event.key == pygame.K_w and huvud_info[2] != 3:
                huvud_info[2] = 1
            elif event.key == pygame.K_a and huvud_info[2] != 0:
                huvud_info[2] = 2
            elif event.key == pygame.K_s and huvud_info[2] != 1:
                huvud_info[2] = 3

    if huvud_info[2] == 0:
        huvud_info[0] += 1
    elif huvud_info[2] == 1:
        huvud_info[1] -= 1
    elif huvud_info[2] == 2:
        huvud_info[0] -= 1
    else:
        huvud_info[1] += 1

    bräde = deepcopy(tomt_bräde)
    bräde[huvud_info[1]][huvud_info[0]] = "H"

    rita_bräde()

    
    pygame.display.flip()
    sleep(0.1)

