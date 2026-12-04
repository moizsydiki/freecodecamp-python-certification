full_dot = '●'
empty_dot = '○'

def create_character(name, strength, intelligence, charisma):
    if not isinstance(name, str):
        return 'The character name should be a string'

    if name == '':
        return 'The character should have a name'
    
    if len(name) > 10:
        return 'The character name is too long'
    
    if ' ' in name:
        return 'The character name should not contain spaces'

    if not all(isinstance(value, int) for value in [strength, intelligence, charisma]):
        return 'All stats should be integers'

    if any(value < 1 for value in [strength, intelligence, charisma]):
        return 'All stats should be no less than 1'

    if any(value > 4 for value in [strength, intelligence, charisma]):
        return 'All stats should be no more than 4'

    if sum([strength, intelligence, charisma]) != 7:
        return 'The character should start with 7 points'

    return f"""{name}
STR {full_dot * strength}{empty_dot * (10 - strength)}
INT {full_dot * intelligence}{empty_dot * (10 - intelligence)}
CHA {full_dot * charisma}{empty_dot * (10 - charisma)}"""

    


character = create_character('moiz', 1, 2, 4)
print(character)
    