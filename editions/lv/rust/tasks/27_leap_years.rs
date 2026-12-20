// UZDEVUMS: Garie gadi
// PUNKTI: 15
// GRĀMATA: 22
// MĒRĶIS: Izvadi vienā rindā visus garos gadus no 1984 līdz 2028 un pēc tam to
// skaitu. Gads ir garais, ja tas dalās ar 4, bet ne ar 100, vai arī ja
// tas dalās ar 400.
// SAGAIDĀMS:
// 1984 1988 1992 1996 2000 2004 2008 2012 2016 2020 2024 2028
// Garo gadu skaits: 12
// BEIGAS
fn ir_garais_gads(gads: i32) -> bool {
    // TODO: izmanto pilno likumu.
    gads % 4 == 0
}

fn main() {
    println!("{}", ir_garais_gads(2000));
}
