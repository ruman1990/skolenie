import pandas as pd
import psycopg2

conn = psycopg2.connect(
    host = "localhost",
    database = "postgres",
    user = "postgres",
    password = "adminadmin"
)
df = pd.read_sql("select * from objednavky_view",conn)
df["mesiac"] = df["datum"].dt.to_period("M").dt.to_timestamp().dt.date
df["hodnota"] = df["mnozstvo"] * df["cena"]
df = df.groupby(["mesiac","typ"]).agg(
    pocet_objednavok=("objednavka_id","nunique"),
    ks=("mnozstvo","sum"),
    obrat = ("hodnota","sum")
).reset_index()
df.to_excel("analyza.xlsx",index=False)

import smtplib
from email.message import EmailMessage

# Vytvorenie správy
msg = EmailMessage()
msg.set_content("Report obratu za mesiace")
msg["Subject"] = "Testovací email"
msg["From"] = "FROM@FROM.sk"
msg["To"] = "TO@TO.SK"
with open("analyza.xlsx","rb") as f:
    msg.add_attachment(f.read(),maintype="application",
        subtype="vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        filename="analyza.xlsx")

with smtplib.SMTP_SSL("smtp.m1.websupport.sk", 465) as smtp:
    smtp.login("FROM@FROM.sk", "HESLO")
    smtp.send_message(msg)