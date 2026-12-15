# 本檔案由 solomonjoeykao 於 2026-12 修改（繁體中文／日文雙語化），原作者：Stargazed-Dreamer，依 Apache License 2.0 授權。
from mesugaki import Mesugaki, set_language
Mesugaki.use_original_location_hint = True
Mesugaki.use_original_location_hint = False
Mesugaki.test_mode = True
set_language("ja")   # 改成 "zh_TW" 就是繁體中文


def a():
	def b():
		1/0
	b()

with Mesugaki():
	#a()
	1

from mesugaki import alwaysMesugaki
#from mesugaki import stopMesugaki
#alwaysMesugaki.stop()
a()
'''
1/0'''
