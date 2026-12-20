// UZDEVUMS: Romiešu cipari
// PUNKTI: 30
// GRĀMATA: 39
// MĒRĶIS: Izvadi skaitļus no 1 līdz 20 ar romiešu cipariem. Uzraksti funkciju,
// kas izvada vienu simbolu tik reižu, cik tas ietilpst, un atdod to, kas
// palicis pāri.
// SAGAIDĀMS:
// 1 = I
// 2 = II
// 3 = III
// 4 = IV
// 5 = V
// 6 = VI
// 7 = VII
// 8 = VIII
// 9 = IX
// 10 = X
// 11 = XI
// 12 = XII
// 13 = XIII
// 14 = XIV
// 15 = XV
// 16 = XVI
// 17 = XVII
// 18 = XVIII
// 19 = XIX
// 20 = XX
// BEIGAS
fn romiesu(n: u32) {
    // TODO: X, IX, V, IV un I, sākot ar lielāko.
    print!("{n}");
}

fn main() {
    for n in 1..=20 {
        print!("{n} = ");
        romiesu(n);
        println!();
    }
}
