from abc import ABC, abstractmethod
class Chamption():
    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        self.base_hp =  base_hp
        self.base_atk =  base_atk
        pass

    @abstractmethod
    def calculate_skill_damage(self):
        pass

    def get_combat_power(self):
        return self.base_hp + (self.calculate_skill_damage() * 1.5)

    def __add__(self, other):
        return self.get_combat_power() + other.get_combat_power()
    
    def __gt__(self, other):
        return self.get_combat_power() > other.get_combat_power()

class Warrior(Chamption):
    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus: int):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.shield_bonus
    
class Mage(Chamption):
    def __init__(self, champion_id, name, base_hp, base_atk, ability_power: float):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power

champion_pool = {
    "WAR01": Warrior(
        champion_id="WAR01", 
        name="Rikkei Knight", 
        base_hp=1200, 
        base_atk=300, 
        shield_bonus=150
    ),
    "WAR02": Warrior(
        champion_id="WAR02", 
        name="Steel Guardian", 
        base_hp=1500, 
        base_atk=250, 
        shield_bonus=200
    ),
    "MAG01": Mage(
        champion_id="MAG01", 
        name="Rikkei Wizard", 
        base_hp=800, 
        base_atk=500, 
        ability_power=1.5  
    )
}

def menu():
    print('''\n------ MENU HỆ THỐNG ------
1. Hiển thị bể tướng hiện có
2. Thêm quân cờ mới
3. So sánh 2 quân cờ
4. Tính tổng chiến lực Đội Hình Ra Sân
5. Thoát chương trình''')
    
def main():
    while True:
        menu()
        try:
            choice = int(input('Lựa chọn của bạn (1-5): '))
        except ValueError:
            print('Lựa chọn phải là số nguyên')

        match choice:
            case 1:
                print('--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---')
                print(f'{'Mã':<6} | {'Tên tướng':<15} | {'Hệ':<8} | {'HP':<6} | {'ATK':<6} | {'Chỉ số riêng':<15} | {'Chiến lực'}')
                print('-'*85)

                for item in champion_pool.values():

                    if isinstance(item, Warrior):
                        he = 'Warrior'
                        chi_so_rieng = f'Armor: {item.shield_bonus}'
                    elif isinstance(item, Mage):
                        he = 'Mage'
                        chi_so_rieng = f'Mana: {item.ability_power}'

                    print(f'{item.champion_id:<6} | {item.name:<15} | {he:<8} | {item.base_hp:<6} | {item.base_atk:<6} | {chi_so_rieng:<15} | {item.get_combat_power()}')
                print('-'*85)

            case 2:
                print('--- THÊM QUÂN CỜ MỚI ---')

                champion_id = input('Nhập mã quân cờ: ').strip().upper()

                if champion_id in champion_pool:
                    print('Mã quân cờ đã tồn tại!')
                    continue

                name = input('Nhập tên tướng: ').strip()

                try:
                    base_hp = int(input('Nhập HP: '))
                    base_atk = int(input('Nhập ATK: '))
                except ValueError:
                    print('HP và ATK phải là số!')
                    continue

                champion_type = input('Nhập hệ tướng (Warrior/Mage): ').strip().lower()

                if champion_type == 'warrior':

                    try:
                        shield_bonus = int(input('Nhập lượng giáp cộng thêm: '))
                    except ValueError:
                        print('Giáp cộng thêm phải là số!')
                        continue

                    champion_pool[champion_id] = Warrior(
                        champion_id,
                        name,
                        base_hp,
                        base_atk,
                        shield_bonus
                    )

                elif champion_type == 'mage':

                    try:
                        ability_power = float(input('Nhập hệ số sức mạnh phép thuật: '))
                    except ValueError:
                        print('Hệ số sức mạnh phép thuật phải là số!')
                        continue

                    champion_pool[champion_id] = Mage(
                        champion_id,
                        name,
                        base_hp,
                        base_atk,
                        ability_power
                    )

                else:
                    print('Hệ tướng không hợp lệ!')
                    continue

                print('Thêm quân cờ thành công!')

            case 3:
                print('--- SO SÁNH 2 QUÂN CỜ ---')

                id_1 = input('Nhập mã quân cờ thứ nhất: ').strip().upper()
                id_2 = input('Nhập mã quân cờ thứ hai: ').strip().upper()

                if id_1 not in champion_pool or id_2 not in champion_pool:
                    print('Một trong hai mã quân cờ không tồn tại!')
                    continue

                champion_1 = champion_pool[id_1]
                champion_2 = champion_pool[id_2]

                print(f'{champion_1.name}: {champion_1.get_combat_power()}')
                print(f'{champion_2.name}: {champion_2.get_combat_power()}')

                if champion_1 > champion_2:
                    print(f'{champion_1.name} mạnh hơn {champion_2.name}')
                elif champion_2 > champion_1:
                    print(f'{champion_2.name} mạnh hơn {champion_1.name}')
                else:
                    print('Hai quân cờ có chiến lực bằng nhau!')

            case 4:
                print('--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH ---')

                team_ids = input(
                    'Nhập các mã quân cờ (cách nhau bởi dấu phẩy): '
                ).strip().upper().split(',')

                total_power = 0

                for champion_id in team_ids:
                    champion_id = champion_id.strip()

                    if champion_id not in champion_pool:
                        print(f'{champion_id} không tồn tại!')
                        continue

                    total_power += champion_pool[champion_id]

                print(f'Tổng chiến lực đội hình: {total_power}')

            case 5:
                print('Cảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!')
                break

            case _:
                print('Lựa chọn của bạn không hợp lệ!')


main()