// UZDEVUMS: Limonādes galdiņš
// PUNKTI: 25
// GRĀMATA: 30
// MĒRĶIS: Pabeidz pardot() un papildinat(), kas aizņemas galdiņu ar &mut. Lai
// pārdotu, vajag pietiekami daudz glāžu, lai iepirktu, pietiekami daudz
// naudas. Izspēlē pēcpusdienu funkcijā main un izvadi, cik glāžu
// palicis, cik pārdots un cik naudas kasē.
// SAGAIDĀMS:
// Pārdotas 4 glāzes
// Pārdotas 3 glāzes
// Tikai 3 glāzes, nevar pārdot 5
// Nepietiek naudas jaunām glāzēm
// Nopērk 12 glāzes par 300 c
// Pārdotas 5 glāzes
// Pārdotas 6 glāzes
// Glāzes palikušas: 4
// Glāzes pārdotas: 18
// Kasē: 600 c
// BEIGAS
struct Galdins {
    glazes: u32,
    nauda: u32,
    pardots: u32,
}

fn pardot(galdins: &mut Galdins, vajag: u32, cena: u32) {
    // TODO: pārdod tikai tad, ja glāžu pietiek, un pasaki to.
    galdins.glazes -= vajag;
    galdins.nauda += vajag * cena;
    println!("Pārdotas {vajag} glāzes");
}

// TODO: papildinat(galdins, glazes, izmaksas)

fn main() {
    let mut galdins = Galdins { glazes: 10, nauda: 0, pardots: 0 };
    pardot(&mut galdins, 4, 50);
    pardot(&mut galdins, 3, 50);
    // TODO: pārdod 5, nopērc 12 par 400 c, nopērc 12 par 300 c, pārdod 5, pārdod 6.
    println!("Glāzes palikušas: {}", galdins.glazes);
    println!("Glāzes pārdotas: {}", galdins.pardots);
    println!("Kasē: {} c", galdins.nauda);
}
