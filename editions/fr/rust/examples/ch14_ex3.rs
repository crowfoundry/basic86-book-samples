fn main() {
    let il_pleut = false;
    let eveille = true;
    let promenade = !il_pleut && eveille;
    println!("Promenade : {promenade}");
    let l_un_ou_l_autre = il_pleut || eveille;
    println!("Pluie ou réveil : {l_un_ou_l_autre}");
}
