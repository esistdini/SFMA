#PE Metadata analysis 
#Utilizes lief python module

import lief

def pe_header_info(filename):
    pe = lief.parse(filename)
    if pe != None:
        print("Machine architecture : ", pe.header.machine.name)
        print("Subsystem : ", pe.optional_header.subsystem.name)
        print("Entry point : ", hex(pe.optional_header.addressof_entrypoint))
        print("PE timestamp : ", pe.header.time_date_stamps)
        print("Number of sections : ", pe.header.numberof_sections)
        print("Optional header size : ", pe.header.sizeof_optional_header)
        print("\n")
        
        READ  = 0x40000000
        WRITE = 0x80000000
        EXEC  = 0x20000000

        for sec in pe.sections:
            print("="*50)
            print(f"Section Name:          {sec.name}")
            print(f"Virtual Address:       0x{sec.virtual_address:08X}")
            print(f"Virtual Size:          0x{sec.virtual_size:08X}")
            print(f"Raw Size:              0x{sec.size:08X}")
            print(f"Raw Offset:            0x{sec.offset:08X}")
            print(f"Characteristics:       0x{sec.characteristics:08X}")
            print(f"Entropy:               {sec.entropy:.4f}")
            print(f"Readable:              {sec.has_characteristic(READ)}")
            print(f"Writable:              {sec.has_characteristic(WRITE)}")
            print(f"Executable:            {sec.has_characteristic(EXEC)}")
            print("="*50)
            print()
