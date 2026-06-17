import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

class AracFiyatModeli:
    def __init__(self, veri_yolu="arac_verisi.csv", veri_modu="karma"):
        self.veri_yolu = veri_yolu
        self.veri_modu = veri_modu
        self.model = RandomForestRegressor(n_estimators=100, random_state=42)
        self.encoders = {}
        self.kategorik_kolonlar = ['marka', 'model', 'yakit', 'vites']
        self._veriyi_hazirla_ve_egit()

    def _veriyi_hazirla_ve_egit(self):
        df_tum = pd.read_csv(self.veri_yolu)
        df = df_tum.copy()

        df.dropna(subset=['fiyat', 'marka', 'model'], inplace=True)

        for kolon in self.kategorik_kolonlar:
            le = LabelEncoder()
            df[kolon] = le.fit_transform(df[kolon].astype(str))
            self.encoders[kolon] = le

        silinecek_kolonlar = ["fiyat", "kaynak", "ilan_no", "site", "veri_tipi"]
        X = df.drop(columns=silinecek_kolonlar, errors="ignore")
        y = df["fiyat"]

        # --- YENİ EKLENEN İSTATİSTİK VE RAPORLAMA KISMI ---
        # Verinin %80'iyle eğitim yap, %20'sini modelden sakla (Test için)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Sadece %80 ile eğit
        self.model.fit(X_train, y_train)
        
        # Sakladığımız %20'yi modele sorup kendini test etmesini sağlayalım
        y_pred = self.model.predict(X_test)
        
        mae = mean_absolute_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        print("\n" + "="*40)
        print(" 📈 MODEL BAŞARI RAPORU")
        print("="*40)
        print(f"Eğitim Verisi: {len(X_train)} adet araç")
        print(f"Test Verisi: {len(X_test)} adet araç")
        print(f"Doğruluk Oranı (R2 Score): %{r2 * 100:.2f}")
        print(f"Ortalama Sapma (Hata Payı): ±{mae:,.0f} TL")
        print("="*40 + "\n")

        # Raporu aldıktan sonra, en iyi tahmin için modelimizi TÜM veriyle (%100) tekrar eğitelim (Production Mode)
        self.model.fit(X, y)
        self.egitim_kolonlari = X.columns

    def tahmin_et(self, arac_bilgileri):
        df_yeni = pd.DataFrame([arac_bilgileri])
        
        for kolon in self.kategorik_kolonlar:
            if kolon in df_yeni.columns:
                try:
                    df_yeni[kolon] = self.encoders[kolon].transform(df_yeni[kolon].astype(str))
                except ValueError:
                    df_yeni[kolon] = -1 

        df_yeni = df_yeni[self.egitim_kolonlari]
        tahmin = self.model.predict(df_yeni)[0]
        return tahmin