fn main() {
    let il_pleut = true;
    let endormi = false;
    let laisse_dans_la_gueule = true;
    let promenade = (!il_pleut && !endormi)
        || laisse_dans_la_gueule;
    println!("Promenade : {promenade}");
}
