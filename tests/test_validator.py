from bot.validators import validate_side


try:
    validate_side("ABC")
except Exception as e:
    print(e)