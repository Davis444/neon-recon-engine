def attach_request_interceptor(
    page,
    request_log,
    response_log,
    endpoints,
    js_files
):

    def on_request(req):
        try:
            url = req.url

            request_log.append({
                "url": url,
                "method": req.method,
                "resource": req.resource_type,
                "headers": dict(req.headers)
            })

            endpoints.add(url)

            if ".js" in url:
                js_files.add(url)

        except:
            pass

    def on_response(res):
        try:
            response_log.append({
                "url": res.url,
                "status": res.status,
                "headers": dict(res.headers)
            })

        except:
            pass

    page.on("request", on_request)
    page.on("response", on_response)