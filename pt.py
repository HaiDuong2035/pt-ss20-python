import logging

roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"
    }
]

logging.basicConfig(
    filename='roster_app.log',
    level=logging.INFO,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s'
)

logging.basicConfig(
    filename='roster_app.log',
    level=logging.WARNING,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s'
)

logging.basicConfig(
    filename='roster_app.log',
    level=logging.ERROR,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s'
)

def find_player_by_id(player_id):
    for index, player in enumerate(roster):
        if player_id == player['plaer_id']:
            return index
    return -1

def display_roster():
    print('--- ĐỘI HÌNH RIKKEI ESPORTS ---')
    print('ID       | Tên tuyển thủ        | Vị trí          | Lương        | Trạng thái')
    print('--------------------------------------------------------------------------------')
    for player in roster:
        try:
            print(f'{player['player_id']:<8} | {(player['name'] + ('[DỰ BỊ]' if player['status'] == 'Benched' else '')):<20} | {player['role']:<15} | {player['salary']:<12} | {player['status']}')
        except:
            player['status'] = 'Unknown'
            print(f'{player['player_id']:<8} | {(player['name'] + ('[DỰ BỊ]' if player['status'] == 'Benched' else '')):<20} | {player['role']:<15} | {player['salary']:<12} | {player['status']}')
    logging.info('Coach viewed the team roster')

def sign_player():
    print('--- CHIÊU MỘ TUYỂN THỦ MỚI ---')
    new_id = input('Nhập mã tuyển thủ: ').strip().upper()
    if find_player_by_id(new_id) != -1:
        print(f'Lỗi: Mã tuyển thủ {new_id} đã tồn tại.')
        logging.warning(f'Failed to sign player - Duplicate player ID {new_id}')
        return
    new_name = input('Nhập tên tuyển thủ: ')
    new_role = input('Nhập vị trí thi đấu: ')
    while True:
        new_salary = input('Nhập mức lương hàng tháng: ').strip()
        try:
            new_salary = int(new_salary)
            if new_salary > 0:
                break
            print('Lương phải là số dương. Vui lòng nhập lại.')
            logging.warning('Failed to sign player - Invalid salary input')
        except:
            print('Lương phải là số. Vui lòng nhập lại.')
            logging.warning('Failed to sign player - Invalid salary input')
    roster.append({
        "player_id": new_id,
        "name": new_name,
        "role": new_role,
        "salary": new_salary,
        "status": "Active"
    })
    print(f'Thành công: Đã chiêu mộ tuyển thủ {new_name}.')
    logging.info(f'Signed new player {new_name} with salary {new_salary}')

def update_player_status():
    print('--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---')
    find_id = input('Nhập mã tuyển thủ cần cập nhật: ').strip().upper()
    find_index = find_player_by_id(find_id)
    if find_index == -1:
        print(f'Không tìm thấy tuyển thủ mang mã {find_id}.')
        logging.warning(f'Failed to update player - Player ID {find_id} not found')
        return
    print(f'Tuyển thủ: {roster[find_index]['name']}')
    print(f'Vị trí: {roster[find_index]['role']}')
    print(f'Lương hiện tại: {roster[find_index]['salary']}')
    print(f'Trạng thái hiện tại: {roster[find_index]['status']}')
    print('\nBạn muốn cập nhật:')
    print('1. Cập nhật lương')
    print('2. Cập nhật trạng thái thi đấu')
    update_type = input('Chọn chức năng cập nhật (1-2): ')
    if update_type == '1':
        while True:
            old_salary = roster[find_index]['salary']
            new_salary = input('Nhập mức lương hàng tháng: ').strip()
            try:
                new_salary = int(new_salary)
                if new_salary > 0:
                    break
                print('Lương phải là số dương. Vui lòng nhập lại.')
                logging.warning('Failed to sign player - Invalid salary input')
            except:
                print('Lương phải là số. Vui lòng nhập lại.')
                logging.warning('Failed to sign player - Invalid salary input')
        roster[find_index]['salary'] = new_salary
        print(f'Thành công: Đã cập nhật lương cho tuyển thủ {find_id}.')
        logging.info(f'Updated player P01 salary from {old_salary} to {new_salary}')
    elif update_type == '2':
        new_status = input('Chọn trạng thái mới:\n1. Active\n2. Benched\nNhập lựa chọn trạng thái (1-2): ').strip()
        if new_status == '1':
            roster[find_index]['status'] = 'Active'
            print(f'Thành công: Đã cập nhật trạng thái cho tuyển thủ {find_id}.')
        elif new_status == '2':
            roster[find_index]['status'] = 'Benched'
            print(f'Thành công: Đã cập nhật trạng thái cho tuyển thủ {find_id}.')
        else:
            print('Lựa chọn không hợp lệ')
            logging.warning('Invalid choice selected')
    else:
        print('Lựa chọn không hợp lệ')
        logging.warning('Invalid choice selected')

def generate_payroll_report():
    total_salary = 0
    print('--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---')
    print('ID       | Tên tuyển thủ   | Trạng thái | Lương gốc    | Lương thực nhận')
    print('--------------------------------------------------------------------------------')
    try:
        for player in roster:
            real_salary = player['salary'] if player["status"] == 'Active' else player['salary'] * 0.5
            print(f'{player['player_id']:<8} | {player['name']:<15} | {player['status']:<10} | {player['salary']:<12} | {real_salary}')
            total_salary += real_salary
    except:
        print('Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.')
        logging.error('Missing key while generating payroll report')
    print('--------------------------------------------------------------------------------')
    print(f'Tổng quỹ lương hàng tháng: {total_salary}')

def main():
    while True:
        choice = input('''\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS ===== 
1. Xem đội hình thi đấu hiện tại
2. Chiêu mộ tuyển thủ mới
3. Cập nhật lương & Trạng thái thi đấu
4. Báo cáo quỹ lương hàng tháng
5. Thoát hệ thống
================================================== 
Chọn chức năng (1-5): ''')
        print()
        match choice:
            case '1':
                if roster:
                    display_roster()
                else:
                    print('Đội hình hiện đang trống')
            case '2':
                sign_player()
            case '3':
                if roster:
                    update_player_status()
                else:
                    print('Đội hình hiện đang trống')
            case '4':
                if roster:
                    generate_payroll_report()
                else:
                    print('Đội hình hiện đang trống')
            case '5':
                print('Kết thúc chương trình')
                logging.info('User exits roster app')
                break
            case _:
                print('Lựa chọn không hợp lệ')
                logging.warning('Invalid menu choice selected')

main()