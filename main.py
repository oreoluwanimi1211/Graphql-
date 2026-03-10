from graphene import Field, Int, Schema, ObjectType, String


class UserType(ObjectType):
    id = Int()
    name = String()
    age = Int()



class Query(ObjectType):
    User = Field(UserType, user_id=int())

    def resolve_User = 
    # hello = String(name=String(default_value="world"))
    
    # def resolve_hello(self, info, name):
    #     return f'hello {name}'


Schema = Schema(query=Query, auto_camelcase=False)

#  query
gql = ''' 

{
    User(userId:2){
    id 
    name
    age

    }
    
}


'''


if __name__ == "__main__":
    result=Schema.execute((gql))
    print(result)