"""
Module views
"""
# pylint: disable="too-few-public-methods"
# pylint: disable="unused-argument"
from rest_framework.viewsets import ViewSet
from rest_framework.response import Response
from django.core.cache import cache
from .src.autoria_learn.autoria_operations import AutoriaOperations


class AutoriaViewSet:
    """
    Autoria ViewSet
    """
    main = AutoriaOperations()


class GetGroupSwitch(ViewSet, AutoriaViewSet):
    """
    Get Group Switch
    """
    def list(self, request):
        """
        Get Group Switch
        :param request:
        :return:
        """
        data = cache.get('group_switch')
        if data:
            return Response(data)
        data = self.main.get_group_switch()
        cache.set('group_switch', data, timeout=60 * 5)
        return Response(data)


class GetGroupTypes(ViewSet, AutoriaViewSet):
    """
    Get Group Types
    """
    def list(self, request):
        """
        Get Group Types
        :param request:
        :return:
        """
        data = cache.get('group_types')
        if data:
            return Response(data)

        data = self.main.get_group_types()
        cache.set('group_types', data, timeout=60 * 5)
        return Response(data)


class GetGroupYears(ViewSet, AutoriaViewSet):
    """
    Get Group Years
    """
    def list(self, request):
        """
        Get Group Years
        :param request:
        :return:
        """
        data = cache.get('group_years')
        if data:
            return Response(data)
        result = self.main.get_group_years()
        cache.set('group_years', result, timeout=60 * 5)
        return Response(result)


class GetGroupNames(ViewSet, AutoriaViewSet):
    """
    Get Group Names
    """
    def list(self, request):
        """
        Get Group Names
        :param request:
        :return:
        """
        data = cache.get('group_names')
        if data:
            return Response(data)
        result = self.main.get_group_names()
        cache.set('group_names', result, timeout=60 * 5)
        return Response(result)


class GetGroupYear(ViewSet, AutoriaViewSet):
    """
    Get Group Year
    """
    def list(self, request):
        """
        Get Group Year
        :param request:
        :return:
        """
        year = int(request.query_params.get('year'))
        result = self.main.get_group_year(year=year)
        return Response(result)


class GetGroupModelsName(ViewSet, AutoriaViewSet):
    """
    Get Group Models Name
    """
    def list(self, request):
        """
        Get Group Models Name
        :param request:
        :return:
        """
        name = request.query_params.get('name')
        result = self.main.get_group_models(name=name)
        return Response(result)


class GetGroupModelsCity(ViewSet, AutoriaViewSet):
    """
    Get Group Models City
    """
    def list(self, request):
        """
        Get Group Models City
        :param request:
        :return:
        """
        name = request.query_params.get('name')
        city = request.query_params.get('city')
        result = self.main.get_group_model_city(name=name, city=city)
        return Response(result)
