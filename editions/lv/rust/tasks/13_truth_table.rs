// UZDEVUMS: Patiesuma tabula
// PUNKTI: 10
// GRĀMATA: 14
// MĒRĶIS: Izvadi && un || tabulu visiem true un false pāriem, izlīdzinātu tāpat
// kā pie SAGAIDĀMS.
// SAGAIDĀMS:
// a     b     un    vai
// true  true  true  true
// true  false false  true
// false true  false  true
// false false false  false
// BEIGAS
fn main() {
    let t = true;
    let f = false;
    println!("a     b     un    vai");
    println!("{t}  {t}  {}  {}", t && t, t || t);
    // TODO: pārējās trīs rindas.
    println!("{f}", );
}
