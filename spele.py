import pygame
import random

pygame.init()
pygame.mixer.init()

# 1. IESTATĪJUMI
PLATUMS = 600
AUGSTUMS = 400

FONA_KRASA = (20, 20, 60)
SPELETAJA_KRASA = (0, 255, 100)
MONETAS_KRASA = (255, 215, 0)
TEKSTA_KRASA = (255, 255, 255)

ATRUMS = 5
MERKIS = 10

# 2. LOGA UN OBJEKTU IZVEIDE
ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
# Attēlu ielāde
speletaja_attels = pygame.image.load("speletajs.png")
speletaja_attels = pygame.transform.scale(speletaja_attels, (40, 40))

monetas_attels = pygame.image.load("moneta.png")
monetas_attels = pygame.transform.scale(monetas_attels, (25, 25))
pygame.display.set_caption("Monētu mednieks")

pulkstenis = pygame.time.Clock()

fonts = pygame.font.SysFont("Arial", 24, bold=True)
mazs_fonts = pygame.font.SysFont("Arial", 16)
liels_fonts = pygame.font.SysFont("Arial", 36, bold=True)

# Skaņas ielāde
try:
    skana = pygame.mixer.Sound("moneta.wav")
except:
    skana = None

speletajs = pygame.Rect(280, 180, 40, 40)

moneta = pygame.Rect(
    random.randint(20, PLATUMS - 45),
    random.randint(50, AUGSTUMS - 45),
    25, 25
)

punkti = 0
darbojas = True
uzvara = False

# 3. GALVENAIS SPĒLES CIKLS
while darbojas:

    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False

    if not uzvara:

        # Spēlētāja kustība
        taustini = pygame.key.get_pressed()

        if taustini[pygame.K_LEFT] and speletajs.left > 0:
            speletajs.x -= ATRUMS

        if taustini[pygame.K_RIGHT] and speletajs.right < PLATUMS:
            speletajs.x += ATRUMS

        if taustini[pygame.K_UP] and speletajs.top > 0:
            speletajs.y -= ATRUMS

        if taustini[pygame.K_DOWN] and speletajs.bottom < AUGSTUMS:
            speletajs.y += ATRUMS

        # Monētas savākšana
        if speletajs.colliderect(moneta):
            punkti += 1

            if skana is not None:
                skana.play()

            moneta.x = random.randint(20, PLATUMS - 45)
            moneta.y = random.randint(50, AUGSTUMS - 45)

        # Uzvaras pārbaude
        if punkti >= MERKIS:
            uzvara = True

    # 4. ZĪMĒŠANA
    ekrans.fill(FONA_KRASA)

    ekrans.blit(speletaja_attels, speletajs)
    ekrans.blit(monetas_attels, moneta)

    # Punktu skaits
    teksts = fonts.render(
        f"Punkti: {punkti}/{MERKIS}",
        True,
        TEKSTA_KRASA
    )
    ekrans.blit(teksts, (15, 12))

    # Vadības norādes
    norade = mazs_fonts.render(
        "Vadība: bultiņas | Savāc 10 monētas!",
        True,
        (200, 200, 200)
    )
    ekrans.blit(norade, (15, 45))

    # Uzvaras paziņojums
    if uzvara:
        uzvaras_teksts = liels_fonts.render(
            "TU UZVARĒJI!",
            True,
            MONETAS_KRASA
        )

        taisnsturis = uzvaras_teksts.get_rect(
            center=(PLATUMS // 2, AUGSTUMS // 2)
        )

        ekrans.blit(uzvaras_teksts, taisnsturis)

    pygame.display.flip()
    pulkstenis.tick(60)

pygame.quit()
