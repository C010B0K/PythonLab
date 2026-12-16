workers = {'Вася', 'Коля', 'Маша', 'Вера'}

fast_workers = {'Коля', 'Маша'}       # работают быстро
quality_workers = {'Маша', 'Вера'}    # работают качественно
cheap_workers = {'Коля', 'Вера'}      # работают дёшево

# Кто работает быстро, хорошо и дёшево?
good_workers = fast_workers & quality_workers & cheap_workers

print('Быстро, хорошо и дёшево:', good_workers)

# Кто работает криво, медленно и дорого?
bad_workers = workers - fast_workers - quality_workers - cheap_workers

print('Криво, медленно и дорого:', bad_workers)