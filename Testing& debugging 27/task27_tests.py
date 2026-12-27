# (test type, question, expected category; "fallback" = should not be answered)
TESTS = [("Normal", q, c) for q, c in [
    ("What is the course fee?", "fees"), ("Can I pay fees in installments?", "fees"), ("Is the fee refundable?", "fees"),
    ("Do you offer a scholarship?", "fees"), ("Which courses are available?", "courses"), ("Are online classes available?", "courses"),
    ("Do you provide placement support?", "courses"), ("How can I take admission?", "admission"), ("What documents are required?", "admission"),
    ("Can I attend a demo class?", "admission"), ("What are the batch timings?", "timings"), ("What are the office hours?", "timings"),
    ("Will I get a certificate?", "certificates"), ("How can my certificate be verified?", "certificates")]]
TESTS += [("Spelling", q, c) for q, c in [
    ("corse fee", "fees"), ("instalment option", "fees"), ("scholarshp", "fees"), ("discont on fess", "fees"),
    ("onlin clases", "courses"), ("study materail", "courses"), ("admision process", "admission"), ("documnts requird", "admission"),
    ("elgibility", "admission"), ("batch timmings", "timings"), ("evning batch", "timings"), ("certifcate", "certificates"),
    ("dupliate certificate", "certificates")]]
TESTS += [("Unknown", q, "fallback") for q in [
    "tell me a joke", "who won the cricket match", "what is the weather today", "asdfgh qwerty", "do you have a hostel",
    "is parking available", "recommend a movie", "what is the price of gold"]]
