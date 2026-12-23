"""Cambios de texto del rediseño que también van en la app (book.js) y en las notas del profesor (teacher.js).
Se puede ejecutar varias veces: lo que ya está cambiado se deja igual.   python3 src/book/rediseno/textos_app.py"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

BOOK = [  # ej. 21 (colores): sin morado
    ('"Purple: “Since then', '"Green: “Since then'), ('"Red: “I\'m particularly inter', '"Orange: “I\'m particularly inter'),   # U1, p. 15
    ('"Purple: “We have 850', '"Brown: “We have 850'),                                                                      # U3, p. 35
    ('"Purple: “Sorry again', '"Brown: “Sorry again'),                                                                      # U5, p. 59
    ('"purple → ___"', '"brown → ___"'),                                                                                    # U10, p. 117
    ('"Purple: “I would welcome', '"Brown: “I would welcome'),                                                              # U12, p. 137
]
TEACH = [
    ('1 purple f \xa0', '1 green f \xa0'), ('4 amber a \xa05 red d', '4 amber a \xa05 orange d'),                                       # U1 (\xa0 = espacio duro)
    ('purple f (people and structure: five divisions)', 'brown f (people and structure: five divisions)'),                  # U3
    ('green a · orange d · purple b', 'green a · orange d · brown b'),                                                      # U5
    ('amber a · purple e · grey b', 'amber a · brown e · grey b'),                                                          # U10
    ('3 purple a (closing)', '3 brown a (closing)'),                                                                        # U12
    ('"title": "Look at the screen"', '"title": "Look at the photo"'),                                                      # U2, p. 24, ej. 16
    ('Writing · Can we move our call?', 'Writing · A change of plan'),                                                      # U5, p. 59
]

for name, reps in (('book.js', BOOK), ('teacher.js', TEACH)):
    f = os.path.join(ROOT, name); s = open(f, encoding='utf-8').read(); n = 0
    for a, b in reps:
        c = s.count(a); assert c or b in s, (name, 'no encuentro', a)
        s = s.replace(a, b); n += c
    open(f, 'w', encoding='utf-8').write(s); print(name, 'cambios:', n)
