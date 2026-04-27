Name:           vitastor
Version:        3.0.1
Release:        1%{?dist}
Summary:        Vitastor, a fast software-defined clustered block storage / Vitastor — быстрое программно-определяемое кластерное блочное хранилище

License:        VNPL-1.1
URL:            https://vitastor.io/
Source0:        vitastor-3.0.1.tar.gz
Source2:        cpp-btree.tar
Source3:        json11.tar

Source100:      vitastor.users.conf
Source101:      VitastorPlugin.pm

Packager:       ООО "НАЙС СОФТ ГРУПП" 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://niceos.ru/package/%{name}

BuildRequires:  gcc-c++
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  pkgconfig

BuildRequires:  pkgconfig(liburing)
BuildRequires:  pkgconfig(libnl-3.0)
BuildRequires:  pkgconfig(libnl-genl-3.0)
BuildRequires:  gperftools-devel
# BuildRequires:  nodejs
BuildRequires:  libjerasure-devel
BuildRequires:  pkgconfig(libisal)
BuildRequires:  libgf-complete-devel
BuildRequires:  rdma-core-devel

# Proxmox VE plugin (имеет смысл только на x86_64/aarch64)
%ifarch x86_64 aarch64
BuildRequires:  pve-storage
%endif

%description
Vitastor is a small, simple and fast clustered block storage for VM drives.
It is architecturally similar to Ceph: strong consistency, primary replication,
symmetric clustering and automatic data distribution with configurable
redundancy (replication or erasure codes/XOR).

%description -l ru
Vitastor — небольшое, простое и быстрое кластерное блочное хранилище для дисков ВМ.
По архитектуре похоже на Ceph: строгая согласованность, primary-replication,
симметричное кластерирование и автоматическое распределение данных с настраиваемой
избыточностью (репликация или erasure codes/XOR).

%package common
Summary:        Vitastor common utilities / Общие утилиты Vitastor
BuildArch:      noarch

%description common
Common utilities and shared files for Vitastor.

%description -l ru common
Общие утилиты и разделяемые файлы Vitastor.

%package mon
Summary:        Vitastor monitor service / Сервис мониторинга Vitastor
BuildArch:      noarch
Requires:       nodejs
Requires:       lpsolve
Requires:       %{name}-common = %{version}-%{release}

%description mon
Vitastor monitor service. Monitor is a daemon that watches cluster state and
handles failures.

%description -l ru mon
Сервис мониторинга Vitastor. Monitor — демон, отслеживающий состояние кластера и
обрабатывающий отказы.

%package osd
Summary:        Vitastor object storage daemon / Демон хранения объектов Vitastor
Requires:       %{name}-common = %{version}-%{release}
Requires:       %{name}-client = %{version}-%{release}
Requires:       util-linux
Requires:       parted
Requires:       systemd

%description osd
Vitastor OSD stores data and serves read/write requests.

%description -l ru osd
Vitastor OSD хранит данные и обслуживает запросы чтения/записи.

%package client
Summary:        Vitastor client utilities / Клиентские утилиты Vitastor

%description client
Vitastor client library helpers and command-line interface.

%description -l ru client
Клиентские утилиты и командная строка для работы с Vitastor.

%package ublk
Summary:        Vitastor UBLK proxy / Прокси UBLK для Vitastor

%description ublk
io_uring-based user-space block device proxy for Vitastor (UBLK).

%description -l ru ublk
Прокси пользовательского блочного устройства на базе io_uring (UBLK) для Vitastor.

%package nbd
Summary:        Vitastor NBD proxy / Прокси NBD для Vitastor

%description nbd
NBD proxy for exposing Vitastor images via kernel NBD.

%description -l ru nbd
Прокси NBD для экспорта образов Vitastor через NBD ядра.

%package nfs
Summary:        Vitastor NFS proxy / Прокси NFS для Vitastor

%description nfs
Simplified NFS 3.0 proxy for file-based image access emulation.

%description -l ru nfs
Упрощённый прокси NFS 3.0 для эмуляции доступа к образам как к файлам.

%package -n lib%{name}-client
Summary:        Vitastor user-space client library / Пользовательская клиентская библиотека Vitastor
License:        VNPL-1.1 OR GPL-2.0-or-later

%description -n lib%{name}-client
Vitastor user-space client library.

%description -l ru -n lib%{name}-client
Пользовательская клиентская библиотека Vitastor.

%package -n lib%{name}-blk
Summary:        Vitastor blk library / Библиотека blk Vitastor

%description -n lib%{name}-blk
Vitastor blk library.

%description -l ru -n lib%{name}-blk
Библиотека blk Vitastor.

%package -n lib%{name}-kv
Summary:        Vitastor key/value database library / Библиотека key/value Vitastor

%description -n lib%{name}-kv
Vitastor shared key/value database library.

%description -l ru -n lib%{name}-kv
Разделяемая библиотека key/value базы данных Vitastor.

%package -n lib%{name}-devel
Summary:        Development files for Vitastor libraries / Файлы разработки библиотек Vitastor
License:        VNPL-1.1 OR GPL-2.0-or-later
Requires:       lib%{name}-blk%{?_isa} = %{version}-%{release}
Requires:       lib%{name}-client%{?_isa} = %{version}-%{release}

%description -n lib%{name}-devel
Headers and development files for Vitastor client/blk libraries.

%description -l ru -n lib%{name}-devel
Заголовки и файлы разработки для библиотек client/blk Vitastor.

%ifarch x86_64 aarch64
%package -n pve-storage-%{name}
Summary:        Vitastor Proxmox VE Plugin / Плагин Vitastor для Proxmox VE
License:        VNPL-1.1 OR GPL-2.0-or-later
Requires:       /usr/bin/%{name}-cli
Requires:       /usr/bin/%{name}-nbd
Requires:       pve-manager
Requires:       pve-storage

%description -n pve-storage-%{name}
Vitastor Proxmox VE Plugin.

%description -l ru -n pve-storage-%{name}
Плагин Vitastor для Proxmox VE.
%endif

%prep
%autosetup -n %{name} -p1

# Распаковываем бандлы в ожидаемые директории
mkdir -p cpp-btree json11
tar -xf %{SOURCE2} -C cpp-btree
tar -xf %{SOURCE3} -C json11

# Не форсим цветные диагностики в логах сборки
sed -i 's|fdiagnostics-color=always|fdiagnostics-color=auto|' src/CMakeLists.txt

%build
%cmake -DWITH_QEMU=OFF -DWITH_FIO=OFF -GNinja
%cmake_build

%install
%cmake_install

install -d -m 0755 %{buildroot}%{_sysconfdir}/%{name}
install -d -m 0755 %{buildroot}%{_localstatedir}/%{name}
install -d -m 0755 %{buildroot}%{_libexecdir}/%{name}
cp -a mon %{buildroot}%{_libexecdir}/%{name}/

install -d -m 0755 %{buildroot}%{_unitdir}
install -d -m 0755 %{buildroot}%{_udevrulesdir}
install -m 0644 mon/scripts/vitastor.target %{buildroot}%{_unitdir}/
install -m 0644 mon/scripts/vitastor-mon.service %{buildroot}%{_unitdir}/
install -m 0644 mon/scripts/vitastor-osd@.service %{buildroot}%{_unitdir}/
install -m 0644 mon/scripts/90-vitastor.rules %{buildroot}%{_udevrulesdir}/

install -Dpm0644 %{SOURCE100} %{buildroot}%{_usr}/lib/sysusers.d/vitastor.users.conf

# Install PVE plugin
%ifarch x86_64 aarch64
install -Dpm0644 %{SOURCE101} %{buildroot}%{perl_vendorlib}/PVE/Storage/Custom/VitastorPlugin.pm
%endif

# Чистим лишнее из libexec (всё нужное лежит в systemd/udev директориях)
rm -f %{buildroot}%{_libexecdir}/%{name}/mon/scripts/90-vitastor.rules
rm -f %{buildroot}%{_libexecdir}/%{name}/mon/scripts/make-etcd
rm -f %{buildroot}%{_libexecdir}/%{name}/mon/scripts/vitastor-mon.service
rm -f %{buildroot}%{_libexecdir}/%{name}/mon/scripts/vitastor-osd@.service
rm -f %{buildroot}%{_libexecdir}/%{name}/mon/scripts/vitastor.target

%post mon
%systemd_post vitastor-mon.service

%preun mon
%systemd_preun vitastor-mon.service

%postun mon
%systemd_postun_with_restart vitastor-mon.service

%ifarch x86_64 aarch64
%post -n pve-storage-%{name}
service pvedaemon condrestart ||:

%postun -n pve-storage-%{name}
if [ $1 = 0 ]; then
    service pvedaemon condrestart ||:
fi
%endif

%files
%doc README.md README-ru.md VNPL-1.1.txt GPL-2.0.txt

%files common
%doc README.md README-ru.md VNPL-1.1.txt GPL-2.0.txt
%dir %attr(0770,root,%{name}) %{_localstatedir}/%{name}
%dir %attr(0770,root,%{name}) %{_sysconfdir}/%{name}
%{_usr}/lib/sysusers.d/vitastor.users.conf

%files osd
%{_bindir}/%{name}-osd
%{_bindir}/%{name}-disk
%{_bindir}/%{name}-dump-journal
%{_unitdir}/vitastor-osd@.service
%{_unitdir}/vitastor.target
%{_udevrulesdir}/90-vitastor.rules

%files mon
%{_libexecdir}/%{name}/
%{_unitdir}/vitastor-mon.service

%files client
%{_bindir}/%{name}-cli
%{_bindir}/%{name}-rm
%{_bindir}/vita

%files ublk
%{_bindir}/%{name}-ublk

%files nbd
%{_bindir}/%{name}-nbd

%files nfs
%{_bindir}/%{name}-nfs
%{_bindir}/vitastor-kv

%files -n lib%{name}-blk
# %{_libdir}/lib%{name}_blk.so.*

%files -n lib%{name}-client
%{_libdir}/lib%{name}_client.so.*

%files -n lib%{name}-kv
%{_libdir}/lib%{name}_kv.so.*

%files -n lib%{name}-devel
%{_bindir}/vitastor-kv-stress
%{_libdir}/*.so
%{_includedir}/*
%{_libdir}/pkgconfig/*.pc

%ifarch x86_64 aarch64
%files -n pve-storage-%{name}
%{perl_vendorlib}/PVE/Storage/Custom/VitastorPlugin.pm
%endif

%changelog
* Wed Dec 31 2025 NiceOS Team <niceos@ncsgp.ru> - 3.0.1-1
- Первая сборка для НАЙС.ОС
