// UZDEVUMS: Rezultātu tablo
// PUNKTI: 20
// GRĀMATA: 29
// MĒRĶIS: Uzraksti kopa(), labakais() un skaitit_virs() tā, lai katra funkcija
// rezultātus aizņemtos ar &, nevis paņemtu. Izvadi kopsummu, labāko
// rezultātu, cik rezultātu ir virs 60 un virs 65, un beigās, cik
// rezultātu ir saglabāti.
// SAGAIDĀMS:
// Kopā: 431
// Labākais: 72
// Virs 60: 4
// Virs 65: 3
// Rezultāti saglabāti: 7
// BEIGAS
fn kopa(rezultati: &Vec<u32>) -> u32 {
    let mut summa = 0;
    for s in rezultati {
        summa += *s;
    }
    summa
}

// TODO: labakais(rezultati) un skaitit_virs(rezultati, robeza), abas aizņemas.

fn main() {
    let rezultati: Vec<u32> = vec![55, 61, 48, 72, 66, 59, 70];
    println!("Kopā: {}", kopa(&rezultati));
    println!("Rezultāti saglabāti: {}", rezultati.len());
}
