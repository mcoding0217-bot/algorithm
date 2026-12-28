# 브라우저 안에서 파이게임 제로 1.2.1과 똑같이 움직이게 흉내 내는 파이썬 코드 (Pyodide에서 실행)
# IMAGES(그림 이름과 크기), COLORS(pygame 색), SOUNDS(소리 이름)는 build.py가 앞에 붙인다
import sys, json, math, types, traceback, weakref, re

class _World:
    def __init__(self):
        self.cmds, self.snd, self.timers, self.each, self.anims = [], [], [], [], {}
        self.pressed, self.t = set(), 0.0
W = _World()
G = {}

def _xy(p):
    if hasattr(p, 'pos') and isinstance(p, Actor):
        p = p.pos
    try:
        x, y = p
        return x + 0, y + 0
    except Exception:
        raise TypeError('위치는 (x, y)처럼 숫자 두 개로 써요. 지금 값: %r' % (p,))

def _col(c):
    if isinstance(c, (tuple, list)) and len(c) in (3, 4):
        if any(not 0 <= v <= 255 for v in c):
            raise ValueError('invalid color argument: 색 숫자는 0부터 255까지예요')
        return 'rgb(%d,%d,%d)' % tuple(int(v) for v in c[:3])
    if isinstance(c, str):
        k = c.replace(' ', '').lower()
        if k in COLORS:
            return COLORS[k]
        if re.fullmatch('#[0-9a-f]{6}', k):
            return k
        m = re.fullmatch('gr[ae]y([0-9]{1,3})', k)
        if m and int(m[1]) <= 100:
            return 'rgb({0},{0},{0})'.format(round(int(m[1]) * 2.55))
    raise ValueError('invalid color name: %r' % (c,))

def _pair(a, b):
    return property(lambda s: (getattr(s, a), getattr(s, b)), lambda s, p: (setattr(s, a, p[0]), setattr(s, b, p[1])) and None)

class ZRect:
    _int = False
    def __init__(self, *a):
        if len(a) == 1:
            a = tuple(a[0])
        if len(a) == 2:
            a = (*a[0], *a[1])
        if len(a) != 4:
            raise TypeError('Argument must be rect style object: Rect((x, y), (너비, 높이))로 만들어요')
        self.x, self.y, self.w, self.h = a
    def __setattr__(self, k, v):
        if self._int and k in ('x', 'y', 'w', 'h'):
            v = int(v)
        object.__setattr__(self, k, v)
    def _half(self, v):
        return v // 2 if self._int else v / 2
    width = property(lambda s: s.w, lambda s, v: setattr(s, 'w', v))
    height = property(lambda s: s.h, lambda s, v: setattr(s, 'h', v))
    left = property(lambda s: s.x, lambda s, v: setattr(s, 'x', v))
    top = property(lambda s: s.y, lambda s, v: setattr(s, 'y', v))
    right = property(lambda s: s.x + s.w, lambda s, v: setattr(s, 'x', v - s.w))
    bottom = property(lambda s: s.y + s.h, lambda s, v: setattr(s, 'y', v - s.h))
    centerx = property(lambda s: s.x + s._half(s.w), lambda s, v: setattr(s, 'x', v - s._half(s.w)))
    centery = property(lambda s: s.y + s._half(s.h), lambda s, v: setattr(s, 'y', v - s._half(s.h)))
    center = _pair('centerx', 'centery')
    topleft, topright, bottomleft, bottomright = _pair('left', 'top'), _pair('right', 'top'), _pair('left', 'bottom'), _pair('right', 'bottom')
    midtop, midbottom, midleft, midright = _pair('centerx', 'top'), _pair('centerx', 'bottom'), _pair('left', 'centery'), _pair('right', 'centery')
    size = _pair('w', 'h')
    def colliderect(self, *o):
        x, y, w, h = ZRect(*o)
        return bool(self.w and self.h and w and h) and self.x < x + w and x < self.x + self.w and self.y < y + h and y < self.y + self.h
    def collidepoint(self, *p):
        x, y = _xy(p[0] if len(p) == 1 else p)
        return self.x <= x < self.x + self.w and self.y <= y < self.y + self.h
    def collidelist(self, others):
        return next((i for i, o in enumerate(others) if self.colliderect(o)), -1)
    def collidelistall(self, others):
        return [i for i, o in enumerate(others) if self.colliderect(o)]
    def contains(self, *o):
        x, y, w, h = ZRect(*o)
        return self.x <= x and self.y <= y and self.x + self.w >= x + w and self.y + self.h >= y + h
    def move(self, dx, dy):
        return type(self)(self.x + dx, self.y + dy, self.w, self.h)
    def move_ip(self, dx, dy):
        self.x += dx
        self.y += dy
    def inflate(self, dx, dy):
        return type(self)(self.x - self._half(dx), self.y - self._half(dy), self.w + dx, self.h + dy)
    def clamp_ip(self, *o):
        r = ZRect(*o)
        self.x = max(r.x, min(self.x, r.right - self.w))
        self.y = max(r.y, min(self.y, r.bottom - self.h))
    def copy(self):
        return type(self)(self.x, self.y, self.w, self.h)
    def __iter__(self):
        return iter((self.x, self.y, self.w, self.h))
    def __eq__(self, o):
        try:
            return tuple(self) == tuple(o)
        except TypeError:
            return False
    __hash__ = None
    def __repr__(self):
        return '<%s(%s, %s, %s, %s)>' % ((type(self).__name__,) + tuple(self))

class Rect(ZRect):
    _int = True

def _load(name):
    if name not in IMAGES:
        raise KeyError("No image found like '%s'. Are you sure the image exists?" % (name,))
    return IMAGES[name]

_PLACES = ('topleft', 'midtop', 'topright', 'midleft', 'center', 'midright', 'bottomleft', 'midbottom', 'bottomright')
_AX = {'left': 0, 'center': .5, 'middle': .5, 'right': 1, 'top': 0, 'bottom': 1}
class Actor:
    _RA = {a for a in dir(ZRect) if not a.startswith('_')} | {'w', 'h'}
    _angle = 0.0
    def __init__(self, image, pos=None, anchor=None, **kw):
        for k in kw:
            if k not in _PLACES:
                raise TypeError("Unexpected keyword argument '%s'" % k)
        self.__dict__['_rect'] = ZRect(0, 0, 0, 0)
        self.__dict__['_a'] = (0, 0)
        self._anchor_value = anchor or ('center', 'center')
        self.image = image
        if pos and kw:
            raise TypeError("'pos' argument cannot be mixed with 'topleft', 'topright' etc. argument.")
        if pos:
            self.pos = pos
        elif kw:
            for k, v in kw.items():
                setattr(self, k, v)
        else:
            self.topleft = (0, 0)
    def __getattr__(self, k):
        if k in Actor._RA:
            return getattr(self.__dict__['_rect'], k)
        raise AttributeError("'Actor' object has no attribute '%s'" % k)
    def __setattr__(self, k, v):
        if k in Actor._RA and k not in ('x', 'y'):
            setattr(self._rect, k, v)
        else:
            object.__setattr__(self, k, v)
    def __iter__(self):
        return iter(self._rect)
    def _fit(self):
        p = self.pos
        w, h = self._size
        ax, ay = (_AX[v] * s if isinstance(v, str) else v for v, s in zip(self._anchor_value, (w, h)))
        t = math.radians(self._angle)
        c, s = math.cos(t), math.sin(t)
        q = self._angle % 90 == 0
        bw, bh = abs(w * c) + abs(h * s), abs(w * s) + abs(h * c)
        bw, bh = (round(bw), round(bh)) if q else (max(int(bw), 1), max(int(bh), 1))
        dx, dy = ax - w / 2, ay - h / 2
        self._rect.w, self._rect.h = bw, bh
        self.__dict__['_a'] = (ax, ay) if not self._angle else (bw / 2 + dx * c + dy * s, bh / 2 - dx * s + dy * c)
        self.pos = p
    image = property(lambda s: s._img, lambda s, n: s._setimg(n))
    def _setimg(self, n):
        size = _load(n)
        self._img, self._size = n, size
        self._fit()
    angle = property(lambda s: s._angle, lambda s, v: s._setangle(v))
    def _setangle(self, v):
        self._angle = v
        self._fit()
    anchor = property(lambda s: s._anchor_value, lambda s, v: s._setanchor(v))
    def _setanchor(self, v):
        self._anchor_value = v
        self._fit()
    x = property(lambda s: s._rect.x + s._a[0], lambda s, v: setattr(s._rect, 'x', v - s._a[0]))
    y = property(lambda s: s._rect.y + s._a[1], lambda s, v: setattr(s._rect, 'y', v - s._a[1]))
    def _setpos(self, p):
        self.x, self.y = _xy(p)
    pos = property(lambda s: (s.x, s.y), _setpos)
    def distance_to(self, t):
        x, y = _xy(t)
        return math.hypot(x - self.x, y - self.y)
    def angle_to(self, t):
        x, y = _xy(t)
        return math.degrees(math.atan2(self.y - y, x - self.x))
    def draw(self):
        r = self._rect
        W.cmds.append(['a', self._img, int(r.x) + r.w / 2, int(r.y) + r.h / 2, self._angle])
    def __repr__(self):
        return '<Actor %r pos=%r>' % (self._img, self.pos)

def _isrect(r, name):
    if not isinstance(r, ZRect):
        raise TypeError('screen.draw.%s() requires a rect to draw' % name)
    return [r.x, r.y, r.w, r.h]
def _rp(p):
    x, y = _xy(p)
    return round(x), round(y)
class _Draw:
    _OK = {'color', 'fontsize', 'fontname', 'owidth', 'ocolor', 'shadow', 'scolor', 'background', 'align', 'width', 'angle', 'alpha', 'lineheight', 'sysfontname', 'bold', 'italic', 'underline'}
    def text(self, text, pos=None, **kw):
        at = 'topleft'
        for k in list(kw):
            if k in _PLACES:
                at, pos = k, kw.pop(k)
            elif k not in self._OK:
                raise TypeError("draw() got an unexpected keyword argument '%s'" % k)
        if pos is None:
            raise ValueError('글자를 놓을 위치가 없어요. (x, y)를 써 주세요')
        x, y = _xy(pos)
        g = kw.get
        W.cmds.append(['t', str(text), x, y, at, g('fontsize') or 24, _col(g('color') or 'white'), g('owidth') or 0, _col(g('ocolor') or 'black'),
                       list(g('shadow') or ()), _col(g('scolor') or 'black'), _col(g('background')) if g('background') else '', g('angle') or 0])
    def textbox(self, text, rect, **kw):
        x, y, w, h = ZRect(rect)
        n = max(1, max(map(len, str(text).split('\n'))))
        self.text(text, center=(x + w / 2, y + h / 2), fontsize=min(h, w / n * 2.6), **kw)
    def circle(self, pos, radius, color):
        W.cmds.append(['c', *_rp(pos), radius, _col(color), 0])
    def filled_circle(self, pos, radius, color):
        W.cmds.append(['c', *_rp(pos), radius, _col(color), 1])
    def rect(self, rect, color):
        W.cmds.append(['r', *_isrect(rect, 'rect'), _col(color), 0])
    def filled_rect(self, rect, color):
        W.cmds.append(['r', *_isrect(rect, 'filled_rect'), _col(color), 1])
    def line(self, start, end, color):
        W.cmds.append(['l', *_rp(start), *_rp(end), _col(color)])
class _Screen:
    draw = _Draw()
    def clear(self):
        self.fill('black')
    def fill(self, color):
        W.cmds = [['f', _col(color)]]
    def blit(self, image, pos):
        w, h = _load(image)
        x, y = _xy(pos)
        W.cmds.append(['a', image, int(x) + w / 2, int(y) + h / 2, 0])
    width = property(lambda s: G.get('WIDTH', 800))
    height = property(lambda s: G.get('HEIGHT', 600))

_KEYS = ['LEFT', 'RIGHT', 'UP', 'DOWN', 'SPACE', 'RETURN', 'ESCAPE', 'LSHIFT', 'RSHIFT', 'LCTRL', 'RCTRL', 'LALT', 'RALT', 'BACKSPACE', 'TAB', 'DELETE',
         'COMMA', 'PERIOD', 'SLASH', 'MINUS', 'EQUALS', 'SEMICOLON'] + [chr(c) for c in range(65, 91)] + ['K_%d' % i for i in range(10)] + ['F%d' % i for i in range(1, 13)]
class _Name(str):
    _kind = ''
    def __repr__(self):
        return '<%s>' % self
    def __str__(self):
        return self._kind + '.' + str.__str__(self)
    __hash__ = str.__hash__
class _Key(_Name):
    _kind = 'keys'
    name = property(lambda s: str.__str__(s))
class _Btn(_Name):
    _kind = 'mouse'
    name = property(lambda s: str.__str__(s))
class _Names:
    def __init__(self, kind, names, cls):
        self.__dict__.update({n: cls(n) for n in names}, _kind=kind)
    def __getattr__(self, n):
        if n.startswith('__'):
            raise AttributeError(n)
        raise AttributeError("type object '%s' has no attribute '%s'" % (self._kind, n))
keys = _Names('keys', _KEYS, _Key)
keymods = _Names('keymods', ['LSHIFT', 'RSHIFT', 'SHIFT', 'LCTRL', 'RCTRL', 'CTRL', 'LALT', 'RALT', 'ALT'], _Key)
mouse = _Names('mouse', ['LEFT', 'MIDDLE', 'RIGHT', 'WHEEL_UP', 'WHEEL_DOWN'], _Btn)
class _Keyboard:
    def __getattr__(self, n):
        if n.startswith('__'):
            raise AttributeError(n)
        if n.upper() not in _KEYS:
            raise AttributeError('The key "%s" does not exist' % n)
        return n.upper() in W.pressed
    def __getitem__(self, k):
        return getattr(self, k.name if isinstance(k, _Key) else k)

def _ref(f):
    return weakref.WeakMethod(f) if isinstance(f, types.MethodType) else weakref.ref(f)
class _Clock:
    def _add(self, fn, delay, every):
        if not callable(fn):
            raise TypeError('clock에는 함수 이름만 써요. 이름 뒤에 괄호 ()를 붙이지 않아요')
        W.timers.append([W.t + delay, every, _ref(fn)])
    def schedule(self, callback, delay):
        self._add(callback, delay, None)
    def schedule_unique(self, callback, delay):
        self.unschedule(callback)
        self.schedule(callback, delay)
    def schedule_interval(self, callback, delay):
        self._add(callback, delay, delay)
    def unschedule(self, callback):
        W.timers = [x for x in W.timers if x[2]() not in (None, callback)]
        W.each = [x for x in W.each if x != callback]
    def each_tick(self, callback):
        W.each.append(callback)
    def _tick(self, dt):
        W.t += dt
        for f in list(W.each):
            if f in W.each:
                f(dt)
        while W.timers:
            i = min(range(len(W.timers)), key=lambda k: W.timers[k][0])
            if W.timers[i][0] > W.t:
                break
            _, every, ref = W.timers.pop(i)
            fn = ref()
            if fn:
                if every is not None:
                    self.schedule_interval(fn, max(every, 1e-3))
                fn()

def _bo(p):
    for lim, a, b in ((1 / 2.75, 0, 0), (2 / 2.75, 1.5 / 2.75, .75), (2.5 / 2.75, 2.25 / 2.75, .9375)):
        if p < lim:
            return 7.5625 * (p - a) ** 2 + b
    return 7.5625 * (p - 2.625 / 2.75) ** 2 + .984375
def _oe(n):
    return 1.0 if n == 1 else 2 ** (-10 * n) * math.sin((n - .075) * 2 * math.pi / .3) + 1
def _ioe(n):
    q, s = n * 2 - 1, .1125
    if n == 1:
        return 1.0
    v = math.sin((q - s) * 2 * math.pi / .45) / 2
    return -(2 ** (10 * q)) * v if q < 0 else 2 ** (-10 * q) * v + 1
_TWEEN = {'linear': lambda n: n, 'accelerate': lambda n: n * n, 'decelerate': lambda n: -n * (n - 2),
          'accel_decel': lambda n: 2 * n * n if n < .5 else 1 - 2 * (1 - n) ** 2,
          'out_elastic': _oe, 'in_elastic': lambda n: 1 - _oe(1 - n) if n else 0.0, 'in_out_elastic': _ioe,
          'bounce_end': _bo, 'bounce_start': lambda n: 1 - _bo(1 - n), 'bounce_start_end': lambda n: (1 - _bo(1 - 2 * n)) / 2 if n < .5 else _bo(2 * n - 1) / 2 + .5}
class Animation:
    def __init__(self, obj, tween='linear', duration=1, on_finished=None, **targets):
        self.object, self.targets, self.function, self.duration, self.on_finished = obj, targets, _TWEEN[tween], duration, on_finished
        self.t, self.running, self.initial = 0, True, {}
        for k in targets:
            if not hasattr(obj, k):
                raise ValueError('object %r has no attribute %s to animate' % (obj, k))
            self.initial[k] = getattr(obj, k)
            old = W.anims.get((id(obj), k))
            if old:
                del old.targets[k]
                if not old.targets:
                    old.stop()
            W.anims[id(obj), k] = self
        clock.each_tick(self.update)
    def update(self, dt):
        self.t += dt
        n = self.t / self.duration if self.duration else 2
        if n > 1:
            self.stop(True)
            if self.on_finished:
                self.on_finished()
            return
        n = self.function(n)
        mix = lambda a, b: a + (b - a) * n
        for k, b in list(self.targets.items()):
            a = self.initial[k]
            setattr(self.object, k, tuple(map(mix, a, b)) if isinstance(a, (tuple, list)) else mix(a, b))
    def stop(self, complete=False):
        self.running = False
        for k, v in self.targets.items():
            if complete:
                setattr(self.object, k, v)
            W.anims.pop((id(self.object), k), None)
        self.targets = {}
        clock.unschedule(self.update)
def animate(object, tween='linear', duration=1, on_finished=None, **targets):
    return Animation(object, tween, duration, on_finished, **targets)

class _Sound:
    def __init__(self, n):
        self.n = n
    def play(self, loops=0):
        W.snd.append([self.n, 'play'])
    def stop(self):
        W.snd.append([self.n, 'stop'])
    def set_volume(self, v):
        W.snd.append([self.n, 'vol', v])
class _Sounds:
    def __getattr__(self, n):
        if n.startswith('__'):
            raise AttributeError(n)
        if n not in SOUNDS:
            raise AttributeError("No sound found like '%s'. Are you sure the sound exists?" % n)
        return _Sound(n)
class _Images:
    def __getattr__(self, n):
        if n.startswith('__'):
            raise AttributeError(n)
        _load(n)
        return n
class _Music:
    def __getattr__(self, n):
        raise AttributeError('music은 이 화면에서 쓸 수 없어요. 내 컴퓨터에서 music 폴더를 만들어 써 봐요')
screen, keyboard, clock, sounds, images, music = _Screen(), _Keyboard(), _Clock(), _Sounds(), _Images(), _Music()
def _exit(*a):
    raise SystemExit
_NAMES = dict(exit=_exit, quit=_exit, Actor=Actor, Rect=Rect, ZRect=ZRect, screen=screen, keyboard=keyboard, keys=keys, keymods=keymods, mouse=mouse, clock=clock,
              animate=animate, sounds=sounds, images=images, music=music)
_run = types.ModuleType('pgzrun')
_run.go = lambda: None
_pz = types.ModuleType('pgzero')
_pz.builtins = types.ModuleType('pgzero.builtins')
_pz.builtins.__dict__.update(_NAMES)
sys.modules.update({'pgzrun': _run, 'pgzero': _pz, 'pgzero.builtins': _pz.builtins})

def _err(e):
    line = e.lineno if isinstance(e, SyntaxError) and e.filename == 'game.py' else None
    for fr in traceback.extract_tb(e.__traceback__):
        if fr.filename == 'game.py':
            line = fr.lineno
    return {'type': type(e).__name__, 'line': line, 'msg': str(e.args[0]) if isinstance(e, (KeyError, SyntaxError)) and e.args else str(e)}

def _start(src):
    global W, G
    W = _World()
    G = {'__name__': '__main__', **_NAMES}
    try:
        exec(compile(src, 'game.py', 'exec'), G)
        d = G.get('draw')
        if callable(d) and d.__code__.co_argcount:
            raise TypeError('draw() must not take any arguments.')
        return json.dumps({'W': int(G.get('WIDTH', 800)), 'H': int(G.get('HEIGHT', 600)), 'title': str(G.get('TITLE', 'Pygame Zero Game')), 'go': 'pgzrun.go' in src})
    except BaseException as e:
        return json.dumps({'err': _err(e)})

def _event(name, **ev):
    h = G.get(name)
    if callable(h):
        c = h.__code__
        want = c.co_varnames[:c.co_argcount]
        for n in want:
            if n not in ev:
                raise AttributeError("'Event' object has no attribute '%s' (%s의 괄호 안에는 %s만 쓸 수 있어요)" % (n, name, ', '.join(ev)))
        h(**{n: ev[n] for n in want})

def _step(dt, events):
    W.snd = []
    for kind, *a in events:
        if kind in ('kd', 'ku'):
            k = getattr(keys, a[0])
            (W.pressed.add if kind == 'kd' else W.pressed.discard)(a[0])
            if kind == 'kd':
                _event('on_key_down', key=k, mod=0, unicode=a[1])
            else:
                _event('on_key_up', key=k, mod=0)
        elif kind == 'mm':
            _event('on_mouse_move', pos=(a[0], a[1]), rel=(a[2], a[3]), buttons={getattr(mouse, b) for b in a[4]})
        else:
            _event('on_mouse_down' if kind == 'md' else 'on_mouse_up', pos=(a[0], a[1]), button=getattr(mouse, a[2]))
    clock._tick(dt)
    u = G.get('update')
    if callable(u):
        u(dt) if u.__code__.co_argcount else u()
    keep, W.cmds = W.cmds, []
    d = G.get('draw')
    if callable(d):
        d()

def _frame(dt, events):
    try:
        _step(dt, json.loads(events))
        r = {}
    except BaseException as e:
        r = {'err': _err(e)}
    r.update(c=W.cmds, s=W.snd, W=int(G.get('WIDTH', 800)), H=int(G.get('HEIGHT', 600)))
    return json.dumps(r)
