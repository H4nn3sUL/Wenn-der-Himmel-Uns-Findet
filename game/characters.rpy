define n = Character("Naoto", color="#d9ecff")
define a = Character("Hana", color="#ffb5c5")
define e = Character("Miki", color="#ffe39a")
define r = Character("Sumi", color="#c5c6ff")
define s = Character("Sora", color="#b9ecdf")
define m = Character("Miyake", color="#dddddd")
define p = Character("Hanas Vater", color="#e5c7a8")

default affection_hana = 0
default affection_miki = 0
default affection_sumi = 0
default chosen_route = ""
default persistent.hana_clear = False
default persistent.miki_clear = False
default persistent.sumi_clear = False
default persistent.true_clear = False
default persistent.cg_hana = False
default persistent.cg_miki = False
default persistent.cg_sumi = False
default persistent.cg_true = False

image bg classroom = "images/backgrounds/school/smp_classroom1_day1.webp"
image bg hallway = "images/backgrounds/school/smp_hallway_day1.webp"
image bg coast = "images/backgrounds/romantic_date/wooden_bridgeway_c1day1.webp"
image bg observatory = "images/backgrounds/school/smp_club1_evening1.webp"
image bg festival = "images/backgrounds/romantic_date/Shrine_Summer_Evening.png"
image bg night = "images/backgrounds/school/rooftop_area_night1_lights.webp"
image bg rooftop = "images/backgrounds/school/rooftop_area_day1.webp"
image bg cafe = "images/backgrounds/romantic_date/coffee_shop_evening1.webp"
image bg sakura = "images/backgrounds/romantic_date/Shrine_Spring_Evening.png"
image bg city = "images/backgrounds/streets_city/Street_Spring_Evening.png"

image hana neutral = "images/sprites/hana/uniform/Hana_SummerSera_Smile.png"
image hana happy = "images/sprites/hana/uniform/Hana_SummerSera_EyesClosed_Smile.png"
image hana shy = "images/sprites/hana/uniform/Hana_SummerSera_Smile_Blush.png"
image hana sad = "images/sprites/hana/uniform/Hana_SummerSera_Frown.png"
image hana surprised = "images/sprites/hana/uniform/Hana_SummerSera_Open.png"
image hana casual = "images/sprites/hana/casual/Hana_Casual_Smile.png"
image miki neutral = "images/sprites/miki/uniform/Miki_Seifuku_Smile.png"
image miki happy = "images/sprites/miki/uniform/Miki_Seifuku_OpenSmile.png"
image miki shy = "images/sprites/miki/uniform/Miki_Seifuku_Smile_Blush.png"
image miki sad = "images/sprites/miki/uniform/Miki_Seifuku_Frown.png"
image miki surprised = "images/sprites/miki/uniform/Miki_Seifuku_OpenSmile_ClosedEyes.png"
image miki casual = "images/sprites/miki/casual/Miki_Casual_Smile.png"
image sumi neutral = "images/sprites/sumi/uniform/Sumi_WinterUni_Smile.png"
image sumi happy = "images/sprites/sumi/uniform/Sumi_WinterUni_EyesClosed_Smile.png"
image sumi shy = "images/sprites/sumi/uniform/Sumi_WinterUni_Smile_Blush.png"
image sumi sad = "images/sprites/sumi/uniform/Sumi_WinterUni_Frown.png"
image sumi surprised = "images/sprites/sumi/uniform/Sumi_WinterUni_Open.png"
image sora neutral = "images/sprites/sora/uniform/Sora_WinterUni_Smile.png"

image cg hana = "images/cg/hana/Hana_MaidCG_Smile.png"
image cg miki = "images/cg/miki/Miki_CG_Smile_Blush.png"
image cg sumi = "images/cg/sumi/Sumi_CG_Winter_Smile_Blush.png"
image cg true = "images/backgrounds/school/rooftop_area_night1_lights.webp"

transform heroine_hana:
    xalign 0.78
    yalign 1.0
    zoom 0.24
    on show:
        alpha 0.0
        yoffset 24
        easein .28 alpha 1.0 yoffset 0
    on hide:
        easeout .2 alpha 0.0 yoffset 12

transform heroine_miki:
    xalign 0.78
    yalign 1.0
    zoom 0.82
    on show:
        alpha 0.0
        yoffset 24
        easein .28 alpha 1.0 yoffset 0
    on hide:
        easeout .2 alpha 0.0 yoffset 12

transform heroine_miki_center:
    xalign 0.50
    yalign 1.0
    zoom 0.82

transform heroine_sumi:
    xalign 0.78
    yalign 1.0
    zoom 0.66
    on show:
        alpha 0.0
        yoffset 24
        easein .28 alpha 1.0 yoffset 0
    on hide:
        easeout .2 alpha 0.0 yoffset 12

transform heroine_sumi_left:
    xalign 0.20
    yalign 1.0
    zoom 0.66

transform heroine_sora_right:
    xalign 0.80
    yalign 1.0
    zoom 0.225

transform title_hana:
    xalign 0.61
    yalign 1.0
    zoom 0.22

transform title_miki:
    xalign 0.80
    yalign 1.0
    zoom 0.70

transform title_sumi:
    xalign 0.96
    yalign 1.0
    zoom 0.56

transform cg_fade:
    alpha 0.0
    easein .8 alpha 1.0
