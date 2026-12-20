fn main() {
    let kruzites = 8;
    let cena = 60;
    let kruzites_cena = 5;
    let ienemumi = kruzites * cena;
    let izdevumi = kruzites * kruzites_cena;
    let pelna = ienemumi - izdevumi;
    println!("Ieņēmumi {}, izmaksas {}, peļņa {}",
        ienemumi, izdevumi, pelna);
}
