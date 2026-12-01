# Personajes articulados en estilo papel: partes con grano y sombra (sprites) + cara dibujada en vivo
import math, cairo
import papel as P
from papel import rgb, rrect, sprite, clamp, INK, SKIN, PAPER

HAIR_BLOND, HAIR_BROWN, HAIR_DARK, HAIR_GRAY = (0.93, 0.76, 0.40), (0.42, 0.27, 0.17), (0.20, 0.15, 0.12), (0.62, 0.60, 0.58)

class Char:
    def __init__(self, name, outfit=(0.60, 0.78, 0.92), outfit2=None, hair=HAIR_BLOND, style="long",
                 skin=SKIN, beard=None, hat=None, glasses=False, skirt=True, shoes=(0.35, 0.22, 0.14), cap=None, scarf=None):
        self.k = name; self.outfit = outfit; self.outfit2 = outfit2 or tuple(c * 0.82 for c in outfit)
        self.hair, self.style, self.skin, self.beard, self.hat = hair, style, skin, beard, hat
        self.glasses, self.skirt, self.shoes = glasses, skirt, shoes
        self.cap, self.scarf = cap, scarf

    # ---- partes (centradas en su articulacion) ----
    def _torso(self):
        o, o2, skirt = self.outfit, self.outfit2, self.skirt
        def d(c):
            if skirt:
                c.move_to(-62, -10); c.line_to(62, -10); c.line_to(92, 170); c.line_to(-92, 170); c.close_path(); rgb(c, o); c.fill()
                c.rectangle(-92, 150, 184, 20); rgb(c, o2); c.fill()
            else:
                rrect(c, -66, -10, 132, 150, 30); rgb(c, o); c.fill()
                c.rectangle(-60, 120, 120, 50); rgb(c, o2); c.fill()
            c.move_to(-26, -12); c.line_to(0, 22); c.line_to(26, -12); c.close_path(); rgb(c, self.skin); c.fill()
            if self.scarf:
                rrect(c, -46, -16, 92, 28, 12); rgb(c, self.scarf); c.fill(); c.rectangle(14, 0, 20, 60); c.fill()
        return sprite(("torso", self.k), d, 200, 200, shadow=(6, 10), blur=8)

    def _head(self):
        hair, style, skin = self.hair, self.style, self.skin
        def d(c):
            if style == "long":
                c.move_to(-80, -10); c.curve_to(-100, -130, 100, -130, 80, -10)
                c.curve_to(92, 50, 96, 90, 74, 112); c.curve_to(40, 124, -40, 124, -74, 112); c.curve_to(-96, 90, -92, 50, -80, -10); c.close_path(); rgb(c, hair); c.fill()
            if style == "bun":
                c.arc(0, -98, 34, 0, 6.283); rgb(c, hair); c.fill()
            c.arc(0, 0, 72, 0, 6.283); rgb(c, skin); c.fill()
            for sx in (-1, 1):
                c.arc(sx * 70, 6, 13, 0, 6.283); rgb(c, skin); c.fill()
            if style in ("long", "bun"):
                c.move_to(-76, -14); c.curve_to(-66, -96, 66, -96, 76, -14); c.curve_to(40, -50, -20, -60, -76, -14); rgb(c, hair); c.fill()
            elif style == "short":
                c.move_to(-74, -8); c.curve_to(-74, -92, 74, -92, 74, -8); c.curve_to(50, -48, -50, -48, -74, -8); rgb(c, hair); c.fill()
            if self.beard:
                c.move_to(-64, 14); c.curve_to(-60, 90, 60, 90, 64, 14); c.curve_to(30, 44, -30, 44, -64, 14); rgb(c, self.beard); c.fill()
            if self.cap:
                c.move_to(-76, -30); c.curve_to(-76, -120, 76, -120, 76, -30); c.close_path(); rgb(c, self.cap); c.fill()
                rrect(c, -80, -42, 160, 30, 12); rgb(c, tuple(x * 0.8 for x in self.cap)); c.fill()
                c.arc(0, -112, 18, 0, 6.283); rgb(c, PAPER); c.fill()
            if self.hat:
                c.save(); c.translate(0, -52); c.scale(1, 0.28); c.arc(0, 0, 120, 0, 6.283); c.restore(); rgb(c, self.hat); c.fill()
                rrect(c, -64, -120, 128, 74, 24); c.fill()
                c.rectangle(-64, -66, 128, 14); rgb(c, tuple(x * 0.7 for x in self.hat)); c.fill()
        return sprite(("head", self.k), d, 260, 260, shadow=(6, 10), blur=8)

    def _arm(self):
        o2, skin = self.outfit2, self.skin
        def d(c):
            rrect(c, -15, -6, 30, 92, 15); rgb(c, o2); c.fill()
            c.arc(0, 92, 17, 0, 6.283); rgb(c, skin); c.fill()
        return sprite(("arm", self.k), d, 60, 140, shadow=(4, 6), blur=5)

    def _leg(self):
        skin, shoes, skirt = self.skin, self.shoes, self.skirt
        def d(c):
            c.rectangle(-11, 0, 22, 90); rgb(c, skin if skirt else (0.25, 0.28, 0.38)); c.fill()
            c.save(); c.translate(8, 94); c.scale(1.7, 1); c.arc(0, 0, 13, 0, 6.283); c.restore(); rgb(c, shoes); c.fill()
        return sprite(("leg", self.k), d, 70, 130, shadow=(4, 6), blur=5)

    # ---- dibujo ----
    def draw(self, ctx, x, y, s=1.0, t=0.0, expr="neutral", look=(0, 0), arm_l=None, arm_r=None,
             walk=0.0, flip=False, alpha=1.0, blink=True, tilt=0.0, glasses=None):
        g = self.glasses if glasses is None else glasses
        ctx.save(); ctx.translate(x, y); ctx.scale(s * (-1 if flip else 1), s)
        ctx.push_group()
        b = math.sin(t * 2.3) * 3
        sw = math.sin(walk * 6.0) * 0.45 if walk else 0.0
        al = math.radians(arm_l if arm_l is not None else 12 + 4 * math.sin(t * 2.3)) + (sw if walk else 0)
        ar = math.radians(arm_r if arm_r is not None else -12 - 4 * math.sin(t * 2.3)) - (sw if walk else 0)
        # piernas (origen en la cadera)
        for lx, a in ((-26, sw), (26, -sw)):
            self._leg().blit(ctx, lx, 168, rot=a * 0.6)
        self._arm().blit(ctx, -56, 16 + b, rot=al)
        self._torso().blit(ctx, 0, 12 + b)
        self._arm().blit(ctx, 56, 16 + b, rot=ar)
        ctx.save(); ctx.translate(0, -62 + b); ctx.rotate(tilt)
        self._head().blit(ctx, 0, 0)
        self._face(ctx, t, expr, look, g, blink)
        ctx.restore()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
        ctx.restore()

    def _face(self, ctx, t, expr, look, glasses, blink):
        lx, ly = look[0] * 5, look[1] * 4
        bl = 1.0
        if blink and ((t + hash(self.k) % 7 * 0.37) % 3.6) < 0.12: bl = 0.1
        if expr == "eyes_closed": bl = 0.1
        if expr == "swollen": pass
        ey = 4
        for sx in (-1, 1):
            ex = sx * 28
            ctx.save(); ctx.translate(ex, ey); ctx.scale(1, bl)
            big = expr == "scared"
            if expr == "swollen" and sx == 1:
                ctx.save(); ctx.scale(1, 0.25); ctx.arc(0, 0, 15, 0, 6.283); ctx.restore(); rgb(ctx, (0.55, 0.35, 0.45)); ctx.fill()
                ctx.restore(); continue
            ctx.save(); ctx.scale(1, 1.15); ctx.arc(0, 0, 15 if big else 13, 0, 6.283); ctx.restore(); rgb(ctx, PAPER); ctx.fill()
            ctx.arc(lx, ly, 7 if big else 8, 0, 6.283); rgb(ctx, INK); ctx.fill()
            ctx.arc(lx + 3, ly - 3, 2.4, 0, 6.283); rgb(ctx, PAPER); ctx.fill()
            ctx.restore()
        # cejas
        ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgb(ctx, tuple(c * 0.7 for c in self.hair))
        for sx in (-1, 1):
            if expr in ("scared", "surprised"): ctx.move_to(sx * 14, -26); ctx.line_to(sx * 42, -30)
            elif expr in ("sad", "hurt"): ctx.move_to(sx * 14, -24); ctx.line_to(sx * 42, -16)
            elif expr == "determined": ctx.move_to(sx * 14, -18); ctx.line_to(sx * 42, -26)
            else: ctx.move_to(sx * 15, -22); ctx.line_to(sx * 41, -24)
        ctx.stroke()
        # mejillas
        for sx in (-1, 1): ctx.arc(sx * 44, 26, 10, 0, 6.283)
        rgb(ctx, (0.95, 0.55, 0.50), 0.35); ctx.fill()
        # boca
        rgb(ctx, INK); ctx.set_line_width(5)
        if expr in ("scared", "surprised", "shout"):
            r = 12 if expr == "shout" else 9
            ctx.save(); ctx.translate(0, 40); ctx.scale(1, 1.3); ctx.arc(0, 0, r, 0, 6.283); ctx.restore(); rgb(ctx, (0.35, 0.10, 0.12)); ctx.fill()
        elif expr in ("sad", "hurt"):
            ctx.arc(0, 50, 14, math.pi + 0.5, 2 * math.pi - 0.5); ctx.stroke()
        elif expr == "happy":
            ctx.arc(0, 30, 18, 0.25, math.pi - 0.25); ctx.close_path(); rgb(ctx, (0.45, 0.12, 0.14)); ctx.fill()
        elif expr == "determined":
            ctx.move_to(-12, 40); ctx.line_to(12, 38); ctx.stroke()
        else:
            ctx.arc(0, 30, 14, 0.4, math.pi - 0.4); ctx.stroke()
        if expr in ("sad", "hurt") and (t % 4) > 1.5:
            ctx.save(); ctx.translate(-30, 26 + ((t % 4) - 1.5) * 20); ctx.scale(0.7, 1); ctx.arc(0, 0, 6, 0, 6.283); ctx.restore(); rgb(ctx, (0.6, 0.8, 0.95)); ctx.fill()
        if glasses:
            ctx.set_line_width(5); rgb(ctx, INK)
            for sx in (-1, 1): ctx.new_sub_path(); ctx.arc(sx * 28, 6, 22, 0, 6.283)
            ctx.stroke(); ctx.move_to(-6, 4); ctx.line_to(6, 4); ctx.stroke()

JULIANE = Char("juliane", outfit=(0.58, 0.78, 0.93), hair=HAIR_BLOND, style="long")
MARIA = Char("maria", outfit=(0.66, 0.50, 0.78), hair=HAIR_BROWN, style="bun", skirt=True)
HANS = Char("hans", outfit=(0.70, 0.62, 0.40), hair=HAIR_BROWN, style="short", beard=HAIR_BROWN, hat=(0.82, 0.72, 0.48), skirt=False)
LUMBER = [Char(f"lum{i}", outfit=c, hair=HAIR_DARK, style="short", hat=h, skirt=False, skin=(0.78, 0.58, 0.42))
          for i, (c, h) in enumerate((((0.75, 0.30, 0.25), (0.85, 0.78, 0.55)), ((0.30, 0.50, 0.40), None), ((0.85, 0.65, 0.25), (0.55, 0.42, 0.28))))]
