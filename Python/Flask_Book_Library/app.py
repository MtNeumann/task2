from project import app
import logging
import re

class SensitiveDataFilter(logging.Filter):
    def filter(self, record):
        #Bezpiecznie pobieramy wiadomosc jako string
        try:
            msg = str(record.getMessage())
        except Exception:
            msg = str(record.msg)

        #maskowanie PESEL: 11 cyfr
        msg = re.sub(r'\b\d{11}\b', lambda m: '*' * len(m.group(0)), msg)

        #maskowanie krotkich numerow (np. nr domu, appNo) — liczby od 1 do 5 cyfr
        msg = re.sub(r'\b\d{1,5}\b', lambda m: '*' * len(m.group(0)), msg)

        #nadpisujemy record.msg i czyscimy args, zeby logging nie probowal ponownie formatowac
        record.msg = msg
        record.args = ()
        return True

#filtr do root logger
logging.getLogger().addFilter(SensitiveDataFilter())
logging.getLogger('werkzeug').addFilter(SensitiveDataFilter())


if __name__ == '__main__':
    app.run(debug=True)