%global api_version  0.3

Name:           libcloudproviders
Version:        0.3.6
Release:        1%{?dist}
Summary:        Library for integration of cloud storage providers
Summary(ru):    Библиотека интеграции облачных хранилищ
License:        LGPL-3.0-or-later
URL:            https://gitlab.gnome.org/GNOME/libcloudproviders
Source0:        https://download.gnome.org/sources/libcloudproviders/0.3/libcloudproviders-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  gtk-doc
BuildRequires:  meson
BuildRequires:  vala

BuildRequires:  pkgconfig(gi-docgen)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(gobject-introspection-1.0)

%description
Cross-desktop library for integrating cloud storage providers and
synchronization tools with desktop environments.

%description -l ru
Кросс-десктопная библиотека для интеграции облачных хранилищ и инструментов
синхронизации с графическими окружениями.

%package devel
Summary:        Development files for libcloudproviders
Summary(ru):    Файлы для разработки libcloudproviders
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
Development headers, pkg-config files and introspection data for
libcloudproviders.

%description -l ru -n %{name}-devel
Заголовочные файлы, pkg-config и данные интроспекции для разработки приложений
с использованием libcloudproviders.

%prep
%autosetup -p1

%build
%meson -Denable-gtk-doc=true
%meson_build

%install
%meson_install

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license LICENSE
%doc CHANGELOG README.md
%attr(0755,root,root) %{_libdir}/libcloudproviders.so.0*
%dir %{_libdir}/girepository-1.0
%{_libdir}/girepository-1.0/CloudProviders-%{api_version}.typelib

%files devel
%{_includedir}/cloudproviders/
%{_libdir}/libcloudproviders.so
%{_libdir}/pkgconfig/cloudproviders.pc
%dir %{_datadir}/gir-1.0
%{_datadir}/gir-1.0/CloudProviders-%{api_version}.gir
%dir %{_datadir}/vala
%dir %{_datadir}/vala/vapi
%{_datadir}/vala/vapi/cloudproviders.*
%{_datadir}/gtk-doc/html/libcloudproviders/*

%changelog
* Wed Jan 28 2026 NiceOS Team <niceos@ncsgp.ru> - 0.3.6-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
