from marshmallow import Schema, fields, validate, ValidationError

class UserSchema(Schema):
    username = fields.Str(required=True)
    email = fields.Email(required=True)
    password = fields.Str(required=True, validate=validate.Length(min=8))
    age = fields.Int(required=True, validate=validate.Range(min=18, max=100))

def validate_user(data):
    schema = UserSchema()
    try:
        schema.load(data)
    except ValidationError as err:
        return err

def create_user(username, email, password, age):
    data = {"username": username, "email": email, "password": password, "age": age}
    errors = validate_user(data)
    if errors:
        return {"errors": errors}
    else:
        return {"message": "User created successfully"}

def main():
    username = "john_doe"
    email = "johndoe@example.com"
    password = "strongpassword123"
    age = 30
    result = create_user(username, email, password, age)
    print(result)

    username = "jane_doe"
    email = "janedoe@example.com"
    password = "weak"
    age = 25
    result = create_user(username, email, password, age)
    print(result)

if __name__ == "__main__":
    main()