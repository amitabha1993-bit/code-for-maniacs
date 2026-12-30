from prompt_template import render,chat_prompt
def test_main():
    assert render("Hi {name}, topic {t}",name="A",t="BOQ")=="Hi A, topic BOQ"
    assert chat_prompt("s","u")[1]["content"]=="u"
    try: render("{x}"); assert False
    except KeyError: pass
