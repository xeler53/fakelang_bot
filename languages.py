from fakelanguage import FakeLanguage

OrkishLanguage = FakeLanguage(
    name= "Оркский", 
    description="Язык орков из варсрафт",
    dict={    
        1: ['a', 'n', 'g', 'o', 'l'],
        2: ['Ha', 'Ko', 'No', 'Mu', 'Ag', 'Ka',' Gi', 'ii'],
        3: ['lok', 'tar', 'kaz', 'ruk', 'kek', 'mog', 'zug', 'gul','nuk','aaz', 'kil','ogg'],
        4: ['rega', 'nogu', 'tago', 'uruk', 'kagg', 'zaga', 'grom', 'ogar', 'gesh', 'thok'],
        5: ['regas', 'nogah', 'kazum', 'magan', 'no\'bu', 'golar', 'throm', 'zugas'],
        6: ['thrakk', 'revash', 'nakazz', 'moguna', 'no\'gor', 'gothha', 'raznos', 'ogerin'],
        7: ['lok\'tar', 'gullrok', 'kazreth', 'tov\'osh', 'zil\'nok', 'rath\'is', 'kil\'azi']
    }
)

MinionLanguage = FakeLanguage(
    name= "Миньонский",
    description= "Язык минёнов",
    dict={
        1: ["a", "e", "i", "o", "u", "y"],
        2: ["ba", "pa", "ka", "ta", "be", "pe", "ke", "te", "bi", "pi", "ki", "ti", "bo", "po", "ko", "to", "bu", "pu", "ku", "tu", "la", "le", "li", "lo", "lu"],
        3: ["pok", "poo", "pee", "dul", "sae", "mee", "laa", "lil", "tok", "bop", "bip"],
        4: ["baba", "papa", "kaka", "tata", "pipi", "koko", "toto", "bido", "paka", "bidu", "poka"],
        5: ["bello", "paratu", "papoy", "chasy", "banaa", "bepoo", "gusto", "under", "pivet"],
        6: ["banana", "papaya", "kokoa", "babama", "papapa", "gelato", "kanpai", "paratu", "popopo", "lalala", "lemlem", "madoca", "tankyu"],
        7: ["bananaa", "lukatyu", "pooopoo", "boooooo", "bossiba", "stinkii", "bananin"]

    }
)

ElvishLanguage = FakeLanguage(
    name= "Эльфийский",
    description= "Язык каких то эльфов",
    dict={
        1: ['a', 'e', 'i', 'o', 'u', 'y', 'l', 'r', 'n', 's'],
    
        2: ['al', 'el', 'il', 'or', 'ur', 'en', 'in', 'on', 'ar', 'ir',
     'la', 'le', 'li', 'lo', 'ra', 're', 'ri', 'na', 'ne', 'si'],

        3: ['ael', 'eil', 'ion', 'ian', 'lor', 'nir', 'sel', 'tel', 'van', 'wyn',
     'gal', 'mel', 'nen', 'ral', 'sil', 'tar', 'vor', 'yth', 'zil', 'quen'],
    
        4:  ['aela', 'aera', 'aeth', 'alan', 'alda', 'alma', 'alya', 'amba', 'amin', 'anga',
    'anna', 'aran', 'arda', 'aria', 'arna', 'asta', 'atha', 'avel', 'awen', 'cali'],
        5: ['aegir', 'aelin', 'aeron', 'aethel', 'alcar', 'aldar', 'alfir', 'almar', 'alqua', 'alwen',
    'amarth', 'amdir', 'amrun', 'anfal', 'angar', 'annel', 'annon', 'aranel', 'ardor', 'ariel',
    'arwen', 'astor', 'athan', 'auror', 'avelin', 'awarth', 'calad', 'calen', 'caras', 'caran'],
    
        6: [    'aeglos', 'aelind', 'aerand', 'aethen', 'alagos', 'alasse', 'aldara', 'alfirin', 'alqual', 'alquen',
    'amarth', 'amdirn', 'amrûn', 'anfala', 'angren', 'annûn', 'aranel', 'arduin', 'ariell', 'arphin',
    'arthor', 'astald', 'athanar', 'auriel', 'avelin', 'awarth', 'caladr', 'calenn', 'caradh', 'carand',
    'celeb', 'celos', 'cormar', 'cúrun', 'dagnir', 'dalath', 'dinen', 'dolbar', 'dortho', 'duilin',
    'duvah', 'eithel', 'elanor', 'eldari', 'elenil', 'elent', 'elmar', 'elvenn', 'emlin', 'endore']
    }
)