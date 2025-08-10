"""
17 rutor (x-led), 15 rutor (y-led), 4 rutor med huvud inkluderat (start-storlek)
"""

import pygame
from time import sleep
from copy import deepcopy
from random import randint

ikon = pygame.image.load("ikon.png")

RUTORX = 17
RUTORY = 15

RUTSTORLEK = 30
SKÄRMX = RUTORX*RUTSTORLEK
SKÄRMY = RUTORY*RUTSTORLEK

LJUS_BEIGE = (255, 237, 196)
MÖRK_BEIGE = (250, 232, 191)
LJUS_BLÅ = (80, 80, 255)
MÖRK_BLÅ = (0, 0, 255)
RÖD = (255, 0, 0)
SVART = (0, 0, 0)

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
svansar = []
ny_svansx = 0
ny_svansy = 0
äpple = False
äpplex = 0
äppley = 0
hscore = 0

pygame.init()
skärm = pygame.display.set_mode((SKÄRMX,SKÄRMY))
pygame.display.set_caption("Snake")
pygame.display.set_icon(ikon)

text_font = pygame.font.SysFont("times new roman bold", 30)

start_text = text_font.render("Press any key to continue", True, SVART)
start_rect = start_text.get_rect()
start_rect.center = (SKÄRMX//2, SKÄRMY-50)

slut_text = text_font.render("Press r to restart or q to quit", True, SVART)
slut_rect = slut_text.get_rect()
slut_rect.center = (SKÄRMX//2, SKÄRMY-50)

class Svans:
    def __init__(self, svansx, svansy):
        self.x = svansx
        self.y = svansy
        
def rita_bräde():
    ljus_ruta = True
    for rad in range(RUTORY):
        for kolumn in range(RUTORX):
            if bräde[rad][kolumn] == "":
                if ljus_ruta:
                    rut_färg = LJUS_BEIGE
                else:
                    rut_färg = MÖRK_BEIGE
            elif bräde[rad][kolumn] == "H":
                rut_färg = MÖRK_BLÅ
            elif bräde[rad][kolumn] == "S":
                rut_färg = LJUS_BLÅ
            else:   # Lägg in äpple
                rut_färg = RÖD
            pygame.draw.rect(skärm, rut_färg, (kolumn*RUTSTORLEK, rad*RUTSTORLEK, RUTSTORLEK, RUTSTORLEK))
            ljus_ruta = not ljus_ruta   # Alternerar sanningsvärdet

def skapa_bräde():  # Skapar brädet och returnerar det
    board = deepcopy(tomt_bräde)
    board[huvud_info[1]][huvud_info[0]] = "H"
    for svans in svansar:
        board[svans.y][svans.x] = "S"
    if äpple:
        board[äppley][äpplex] = "Ä"
    return(board)


for kolumn in range(3, 0, -1):
    svansar.append(Svans(kolumn, 7))

kör = True
start_meny = True
slut_meny = False
fr_lista = [] # Följande riktningslista
while kör:
    while start_meny:
        bräde = skapa_bräde()   # Rita brädet
        rita_bräde()
        skärm.blit(start_text, start_rect)
        pygame.display.flip()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                start_meny = False
                kör = False
            elif event.type == pygame.KEYDOWN:
                start_meny = False

        sleep(0.005)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            kör = False
        elif event.type == pygame.KEYDOWN and len(fr_lista) < 2: # Lägger till ny riktning (kan lägga till två under samma gång)
            if event.key == pygame.K_d and (fr_lista == [] and huvud_info[2] != 2\
                                            or fr_lista != [] and fr_lista[0] != 2):
                fr_lista.append(0)
            elif event.key == pygame.K_w and (fr_lista == [] and huvud_info[2] != 3\
                                              or fr_lista != [] and fr_lista[0] != 3):
                fr_lista.append(1)
            elif event.key == pygame.K_a and (fr_lista == [] and huvud_info[2] != 0\
                                              or fr_lista != [] and fr_lista[0] != 0):
                fr_lista.append(2)
            elif event.key == pygame.K_s and (fr_lista == [] and huvud_info[2] != 1\
                                              or fr_lista != [] and fr_lista[0] != 1):
                fr_lista.append(3)

    if fr_lista != []:  # Eventuell riktningsuppdatering
        if fr_lista[0] == 0:
            huvud_info[2] = fr_lista[0]
        elif fr_lista[0] == 1:
            huvud_info[2] = fr_lista[0]
        elif fr_lista[0] == 2:
            huvud_info[2] = fr_lista[0]
        else:
            huvud_info[2] = fr_lista[0]
            
        fr_lista.pop(0)

    ny_svansx = svansar[len(svansar)-1].x   # Eventuell ny svans koordinater hämtas
    ny_svansy = svansar[len(svansar)-1].y
    for svansi in range(len(svansar)-1, 0, -1): # Positionsuppdatering svans
        svansar[svansi].x = svansar[svansi-1].x
        svansar[svansi].y = svansar[svansi-1].y
    svansar[0].x = huvud_info[0]
    svansar[0].y = huvud_info[1]

    # Positionsuppdatering huvud
    bräde = skapa_bräde()
    if huvud_info[2] == 0 and huvud_info[0] != RUTORX-1 and bräde[huvud_info[1]][huvud_info[0]+1] != "S":
        huvud_info[0] += 1
    elif huvud_info[2] == 1 and huvud_info[1] != 0 and bräde[huvud_info[1]-1][huvud_info[0]] != "S":
        huvud_info[1] -= 1
    elif huvud_info[2] == 2 and huvud_info[0] != 0 and bräde[huvud_info[1]][huvud_info[0]-1] != "S":
        huvud_info[0] -= 1
    elif huvud_info[2] == 3 and huvud_info[1] != RUTORY-1 and bräde[huvud_info[1]+1][huvud_info[0]] != "S":
        huvud_info[1] += 1
    else:
        slut_meny = True

    if huvud_info[0] == äpplex and huvud_info[1] == äppley: # Äta äpple
        svansar.append(Svans(ny_svansx, ny_svansy))
        äpple = False

    while äpple == False:   # Nytt äpple
        äpplex = randint(0, RUTORX-1)
        äppley = randint(0, RUTORY-1)
        bräde = skapa_bräde()
        if bräde[äppley][äpplex] == "":
            äpple = True
            
    if slut_meny:
        if len(svansar)-3 > hscore:
            hscore = len(svansar)-3
        hscore_text = text_font.render(("H: "+str(hscore)), True, SVART) # Skriver ut hscore
        hscore_rect = hscore_text.get_rect()
        hscore_rect.center = (SKÄRMX//2, 76)
        skärm.blit(hscore_text, hscore_rect)
        skärm.blit(slut_text, slut_rect)    # Skriver ut slut_text
        pygame.display.flip()

        while slut_meny:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    slut_meny = False
                    kör = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:    # Starta om
                        huvud_info  = [4, 7, 0]
                        svansar = []
                        for kolumn in range(3, 0, -1):
                            svansar.append(Svans(kolumn, 7))
                        äpple = False
                        start_meny = True
                        slut_meny = False
                    elif event.key == pygame.K_q:   # Avsluta
                        slut_meny = False
                        kör = False
        
    if kör:
        bräde = skapa_bräde()   # Rita brädet
        rita_bräde()
        score_text = text_font.render(str(len(svansar)-3), True, SVART) # Skriver ut score
        score_rect = score_text.get_rect()
        score_rect.center = (SKÄRMX//2, 46)
        skärm.blit(score_text, score_rect)
        pygame.display.flip()
        
        sleep(0.1)
        
pygame.quit()
