def profile(age, gender, occupation, smoking, drinking, pet, pet_years):
    if not 18 <= age <= 65 or pet_years < 0 or (pet == 'no' and pet_years != 0):
        raise ValueError('Invalid age or pet duration')
    age_group = '18-25' if age <= 25 else '26-45' if age <= 45 else '46-65'
    pet_group = 'none' if pet == 'no' else '<1 year' if pet_years < 1 else '1-3 years' if pet_years <= 3 else '>3 years'
    return dict(age=age_group, gender=gender, occupation=occupation, smoking=smoking, drinking=drinking, pet=pet_group)

def factor_values(data, user):
    return {factor: float(data.loc[(data.factor == factor) & (data.level == level), 'poor_sleep_pct'].iloc[0]) for factor, level in user.items()}

def score(values):
    return 100 - sum(values.values()) / len(values)

def improve(data, user):
    improved = user.copy()
    suggestions = []
    for factor in ('smoking','drinking'):
        rows = data[(data.factor == factor) & (data.modifiable == 'yes')]
        best = rows.loc[rows.poor_sleep_pct.idxmin(), 'level']
        if user[factor] != best:
            improved[factor] = best
            suggestions.append(f'{factor}: {user[factor]} -> {best}')
    return improved, suggestions

