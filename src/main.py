import pandas as pd
import matplotlib.pyplot as plt

def main():
    print("🚀 Démarrage analyse données...")
    
    # 1. Chargement données
    df = pd.read_csv('data/sample/ventes_test.csv')
    print("✅ Données chargées")
    print(f"Dimensions: {df.shape}")
    
    # 2. Affichage aperçu
    print("\n📊 Aperçu données:")
    print(df.head())
    
    # 3. Calcul profit par ligne
    df['profit'] = df['ventes'] - df['couts']
    
    # 4. Analyse par région
    analyse_region = df.groupby('region').agg({
        'ventes': 'sum',
        'profit': 'sum'
    })
    print("\n📈 Analyse par région:")
    print(analyse_region)
    
    # 5. Génération graphique
    plt.figure(figsize=(10, 6))
    analyse_region['ventes'].plot(kind='bar', color=['skyblue', 'lightcoral'])
    plt.title('Ventes Totales par Région')
    plt.ylabel('Ventes (€)')
    plt.xticks(rotation=0)
    plt.grid(True, alpha=0.3)
    
    # Sauvegarde graphique
    plt.savefig('outputs/graphs/ventes_par_region.png', dpi=300, bbox_inches='tight')
    print("✅ Graphique sauvé: outputs/graphs/ventes_par_region.png")
    
    # 6. Export résultats
    analyse_region.to_csv('outputs/exports/analyse_regions.csv')
    print("✅ Résultats exportés: outputs/exports/analyse_regions.csv")
    
    print("\n🎉 Analyse terminée avec succès!")

if __name__ == "__main__":
    main()
