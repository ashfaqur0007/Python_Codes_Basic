# Good morning 😄
msg=input("> ")
word=msg.split( )
#good morning
emoji=\
    {
        ":)":"😄",
        ":(":"😭"
    }
output=" "
for emo in word:
    output+=emoji.get(emo,emo)+" "
print(output)




