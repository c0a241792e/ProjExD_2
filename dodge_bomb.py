import os
import random
import sys
import pygame as pg
import time


WIDTH, HEIGHT = 1100, 650
DELTA = {              # 練習１：こうかとんの移動量辞書を定義
    pg.K_w: (0, -5),
    pg.K_s: (0, +5),
    pg.K_a: (-5, 0),
    pg.K_d: (+5, 0),
}
os.chdir(os.path.dirname(os.path.abspath(__file__)))


def check_bound(rct: pg.Rect) -> tuple[bool, bool]:
    """
    引数：こうかとんRectかばくだんRect
    戻り値：タプル（横方向判定結果、縦方向判定結果）
    画面内ならTrue、画面外ならFalse
    """
    yoko, tate = True, True
    if rct.left < 0 or WIDTH < rct.right:  # 横方向にはみ出ていたら
        yoko = False
    if rct.top < 0 or HEIGHT < rct.bottom: # 縦方向にはみ出ていたら
        tate = False
    return yoko, tate

def gameover(screen: pg.surface) -> None:  # 演習1.ゲームオーバー画面の関数
    """
    引数：画面Surface
    ゲームオーバー画面の表示（5秒間）
    """
    end = pg.Surface((WIDTH, HEIGHT)) # ゲームオーバー画面用の空Surface
    end.fill((0, 0, 0))  # 画面を黒く塗りつぶす
    end.set_alpha(150)  # 透明度を設定
    screen.blit(end, (0, 0))

    font = pg.font.Font(None, 80)  # フォントとサイズを指定
    txt_sfc = font.render("GameOver", True, (255, 255, 255))  # 文字を白く
    txt_rct = txt_sfc.get_rect(center = (WIDTH/2, HEIGHT/2))  # 画面中央に配置
    screen.blit(txt_sfc, txt_rct)

    kk_sad_img = pg.transform.rotozoom(pg.image.load("fig/8.png"), 0, 2.0)  # 泣き顔こうかとんsurface
    kk_sad_rct1 = kk_sad_img.get_rect(center = (WIDTH/2 - 200, HEIGHT/2))
    kk_sad_rct2 = kk_sad_img.get_rect(center = (WIDTH/2 + 200, HEIGHT/2))
    screen.blit(kk_sad_img, kk_sad_rct1)
    screen.blit(kk_sad_img, kk_sad_rct2)

    pg.display.update()
    time.sleep(5)

def init_bb_imgs() -> tuple[list[pg.Surface], list[int]]:
    """
    戻り値：爆弾Surfaceと加速度のリスト
    時間と共に爆弾が拡大、加速
    """
    bb_imgs = []
    bb_accs = [a for a in range(1, 11)] #  加速度
    for r in range(1, 11):
        bb_img = pg.Surface((20*r, 20*r))
        bb_img.set_colorkey((0, 0, 0))
        pg.draw.circle(bb_img, (255, 0, 0), (10*r, 10*r), 10*r)
        bb_imgs.append(bb_img)

    return bb_imgs, bb_accs


# def get_kk_imgs() -> dict[tuple[int, int], pg.Surface]:
    """
    戻り値：移動量の合計値とSUrfaceの辞書を返す
    跳ぶ方向に従ってこうかとん画像の切り替え
    """
#    kk_img1 = pg.image.load("fig/3.png")
#    kk_img1 = pg.transform.rotozoom(kk_img1, 0, 0.9)
#    kk_img2 = pg.transform.flip(kk_img1, True, False)
#    kk_dict = {
#        ( 0,  0): kk_img0,
#        (+5,  0): kk_img1,
#        (+5, -5)
#        (0, -5)
#        (-5, 0)
#        (-5, 5)
#        (0, 5)
#        (5, 5)
#    }

def main():
    pg.display.set_caption("逃げろ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    bg_img = pg.image.load("fig/pg_bg.jpg")    
    kk_img = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9)
    kk_rct = kk_img.get_rect()
    kk_rct.center = 300, 200
    bb_img = pg.Surface((20, 20))  # 練習２：爆弾用空Surface
    pg.draw.circle(bb_img, (255, 0, 0), (10, 10), 10)  # 練習２：赤い爆弾円
    bb_img.set_colorkey((0, 0, 0))  # 練習２：四隅の黒い部分を透過
    bb_rct = bb_img.get_rect()  #練習２：爆弾rct
    bb_rct.centerx = random.randint(0, WIDTH)  # 練習２：爆弾座標
    bb_rct.centery = random.randint(0, HEIGHT)
    vx, vy = +5, +5  # 練習２：爆弾の速度
    clock = pg.time.Clock()
    tmr = 0

    bb_imgs, bb_accs = init_bb_imgs()  # 拡大、加速を反映
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: 
                return
        screen.blit(bg_img, [0, 0]) 

        if kk_rct.colliderect(bb_rct):
            gameover(screen)  # ゲームオーバー画面の表示
            return  # ゲームオーバー

        key_lst = pg.key.get_pressed()
        sum_mv = [0, 0]
        for key, mv in DELTA.items():  # 練習１
            if key_lst[key]:
                sum_mv[0] += mv[0]
                sum_mv[1] += mv[1]
        # if key_lst[pg.K_UP]:
        #     sum_mv[1] -= 5
        # if key_lst[pg.K_DOWN]:
        #     sum_mv[1] += 5
        # if key_lst[pg.K_LEFT]:
        #     sum_mv[0] -= 5
        # if key_lst[pg.K_RIGHT]
        #     sum_mv[0] += 5
        kk_rct.move_ip(sum_mv)
        if check_bound(kk_rct) != (True, True):
            kk_rct.move_ip(-sum_mv[0], -sum_mv[1])
        screen.blit(kk_img, kk_rct)
        bb_rct.move_ip(vx, vy)  # 練習２：爆弾移動
        yoko, tate = check_bound(bb_rct)
        if not yoko:  # 横方向にはみ出ていたら
            vx *= -1
        if not tate:  # 縦方向にはみ出ていたら
            vy *= -1
        screen.blit(bb_img, bb_rct)  # 練習２：爆弾描画
        pg.display.update()
        
        tmr += 1
        clock.tick(50)

        avx = vx*bb_accs[min(tmr//500, 9)]  # x軸の加速
        avy = vy*bb_accs[min(tmr//500, 9)]  # y軸の加速
        bb_img = bb_imgs[min(tmr//500, 9)]  # 爆弾の拡大
        bb_rct.move_ip(avx, avy)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()
