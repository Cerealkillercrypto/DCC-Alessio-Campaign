# COME CARICARE LO ZIP SU GITHUB

## Metodo più semplice — interfaccia web
1. Estrai `DCC-Alessio-Campaign-v1.zip`.
2. Apri il repository `Cerealkillercrypto/DCC-Alessio-Campaign`.
3. Se il repository è vuoto: **Add file → Upload files**.
4. Trascina **il contenuto della cartella** `DCC-Alessio-Campaign-v1` (non lo ZIP).
5. Commit message consigliato: `Bootstrap DCC Alessio campaign v1`.
6. Conferma il commit su `main`.

## Metodo Git
```bash
git clone https://github.com/Cerealkillercrypto/DCC-Alessio-Campaign.git
cd DCC-Alessio-Campaign
# copia qui dentro il contenuto estratto dello ZIP
git add .
git commit -m "Bootstrap DCC Alessio campaign v1"
git push origin main
```

Dopo il caricamento, la campagna è pronta per Session Zero.
