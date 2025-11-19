def emoji_selection(parameter):
    msg=parameter.split()

    emoji=\
        {
            ":)":"😄",
            ":(":"😭"
        }
    output=" "
    for emo in msg:
        output+=emoji.get(emo,emo)+" "
    return output
    #print(output)#output main code e dekte pari na cause return use kori nai


message=input("> ")
result=emoji_selection(message)
print(result)





