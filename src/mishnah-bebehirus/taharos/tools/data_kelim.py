# -*- coding: utf-8 -*-
# merged from the parts (data_kelim[ABC].py) – edit the parts
import importlib
TITLE = u'כלים'
DARK, GUF, PSK, FIX, MFIX, MOVE, MREFS = {}, {}, {}, {}, {}, {}, {}
for _p in 'ABC':
    _m = importlib.import_module('data_kelim' + _p)
    for _n, _d in (('DARK', DARK), ('GUF', GUF), ('PSK', PSK), ('FIX', FIX), ('MFIX', MFIX), ('MOVE', MOVE), ('MREFS', MREFS)):
        _d.update(getattr(_m, _n, {}))
    RF = getattr(_m, 'RF', u' <small class="rf">(%s)</small>')
