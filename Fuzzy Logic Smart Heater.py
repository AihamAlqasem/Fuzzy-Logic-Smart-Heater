import numpy as np
import matplotlib.pyplot as plt
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# تعريف المتغيرات
temperature = ctrl.Antecedent(np.arange(0, 41, 1), 'temperature')
heater = ctrl.Consequent(np.arange(0, 101, 1), 'heater')

# تعريف المجموعات الضبابية
temperature['cold'] = fuzz.trimf(temperature.universe, [0, 0, 20])
temperature['comfortable'] = fuzz.trimf(temperature.universe, [15, 22, 30])
temperature['hot'] = fuzz.trimf(temperature.universe, [25, 40, 40])

heater['low'] = fuzz.trimf(heater.universe, [0, 0, 50])
heater['medium'] = fuzz.trimf(heater.universe, [25, 50, 75])
heater['high'] = fuzz.trimf(heater.universe, [50, 100, 100])

# قواعد التحكم
rule1 = ctrl.Rule(temperature['cold'], heater['high'])
rule2 = ctrl.Rule(temperature['comfortable'], heater['low'])
rule3 = ctrl.Rule(temperature['hot'], heater['low'])

# نظام التحكم
heater_ctrl = ctrl.ControlSystem([rule1, rule2, rule3])
heater_sim = ctrl.ControlSystemSimulation(heater_ctrl)

# إدخال بيانات درجة الحرارة

temp_input = int(input("please enter the heat..."))  # درجة الحرارة الحالية
heater_sim.input['temperature'] = temp_input

# حساب قيمة التحكم
heater_sim.compute()

# عرض النتائج
print(f'إذا كانت درجة الحرارة {temp_input} درجة مئوية، فإن الإخراج إلى السخان هو: {heater_sim.output["heater"]:.2f}')

# رسم المجموعات الضبابية
temperature.view()
heater.view()
plt.show()